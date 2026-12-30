"""Miniature camera lens, 7 elements, 3.891 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.78486

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.064, -0.048425, 0.022793, -0.04452, -0.019484, 0.063202, -0.036818, 0.0078549),
    3: (-4.6961, -0.013464, -0.038785, 0.016992, -0.0090578, -0.011519, 0.02525, -0.010768),
    4: (-0.94646, -0.070375, 0.060815, -0.0030232, -0.0028974, -0.0039163, -0.004682, 0.0013404),
    5: (0.0, -0.029384, 0.045671, -0.015229, 0.011117, -0.017916, -0.010975, 0.00080187),
    6: (0.0, -0.0065481, 0.014778, -0.0057674, -0.048497, 0.0049784, 0.0072709, -0.0029384),
    7: (17.682, -0.016167, -0.0015222, -0.02144, -0.0043316, 0.0074262, 0.0070825, -1.7126e-05),
    8: (0.0, -0.13434, 0.011544, 0.0055804, 0.0097693, 0.0014243, 0.012546, -0.010949),
    9: (0.0, -0.10706, 0.022297, 0.0013901, 0.0038491, 0.0028948, 0.0019457, -0.0020722),
    10: (6.1816, -0.0040803, 0.0076198, -0.0082186, -0.0015024, 0.0020502, 0.0017123, -0.0012032),
    11: (-3.702, -0.057912, 0.028213, -0.0055522, -0.00035371, -0.00013941, 0.00010743, -2.556e-05),
    12: (0.0, -0.011499, 0.003103, -0.00071514, -5.1506e-05, -3.0771e-05, 1.3181e-05, -1.069e-06),
    13: (-50.85, -0.010438, -0.0040709, 0.00051797, -1.4486e-05, -3.4385e-07, -8.2452e-07, 3.2986e-07),
    14: (-9.8956, -0.038927, 0.0010759, 0.00035204, 2.0896e-05, 7.7642e-07, -5.9059e-07, 3.9644e-09),
    15: (-6.105, -0.037117, 0.0054753, -0.00043267, 4.1541e-06, 8.0966e-07, 3.0509e-08, -2.8638e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.815, 0.1, 1.6713),  # 1
    (0.0, 0.105, 1.6713),  # 2: stop
    (1.29, 0.043, None),
    (1.902, 0.495, 1.7725),
    (11.056, 0.105, None),  # 5
    (-63.698, 0.33, 1.5346),
    (-6.378, 0.457, None),
    (-22.165, 0.281, 1.6613),
    (14.173, 0.326, None),
    (-3.427, 0.941, 1.5352),  # 10
    (-0.891, 0.05, None),
    (-27.086, 0.309, 1.5352),
    (3.554, 0.05, None),
    (2.499, 0.3, 1.768),
    (1.08, 0.594, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.5, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=37.395)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Wide-angle lens, 6 elements, 3.464 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.9908

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-32.079, 0.095206, -0.032156, 0.018834, -0.0072032, 0.00095447, 0.00054723, -0.00025407, 3.2453e-05, -6.7245e-07),
    3: (-79.579, 0.12956, -0.062448, 0.10776, -0.15792, 0.17707, -0.13327, 0.063782, -0.01733, 0.002035),
    5: (-1.4459, 0.038152, -0.014701, 0.02599, 0.057083, -0.32796, 0.62865, -0.61704, 0.31208, -0.064438),
    6: (99.0, -0.013164, 0.0030408, -0.037601, 0.12748, -0.25616, 0.32937, -0.26405, 0.12096, -0.023779),
    7: (75.419, -0.024112, 0.019872, -0.33039, 0.95295, -1.4936, 1.2914, -0.5662, 0.068939, 0.016684),
    8: (3.1781, -0.012923, -0.10027, -0.52127, 1.7213, -2.2759, 1.5727, -0.55576, 0.07175, 0.0037222),
    9: (31.855, -0.11266, 0.10938, -1.1319, 2.5931, -2.9177, 1.7897, -0.5677, 0.07266, 0.0),
    10: (-28.273, -0.13205, 0.31879, -0.76168, 1.0219, -0.84886, 0.45182, -0.14856, 0.02719, -0.0020922),
    11: (-21.983, -0.10739, 0.23689, -0.33166, 0.20695, -0.029874, -0.026509, 0.014352, -0.0028043, 0.00020147),
    12: (-4.1867, -0.14985, 0.15898, -0.15483, 0.11015, -0.054341, 0.018107, -0.0037567, 0.00042885, -2.0415e-05),
    13: (-92.543, -0.054612, 0.01916, -0.018087, 0.011816, -0.0043793, 0.00095876, -0.00012262, 8.4656e-06, -2.4399e-07),
    14: (-4.6332, -0.032794, 0.0081891, -0.0021642, 0.00054584, -0.00010891, 1.4482e-05, -1.1801e-06, 5.3288e-08, -1.0216e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.073, None),  # 1
    (-5.661, 0.23, 1.5444),
    (-8.199, 0.843, None),
    (0.0, -0.183, None),  # 4: stop
    (2.446, 0.478, 1.5444),  # 5
    (32.411, 0.464, None),
    (-12.42, 0.517, 1.5444),
    (-3.242, 0.063, None),
    (-10.381, 0.399, 1.661),
    (5.943, 0.133, None),  # 10
    (-14.969, 1.671, 1.5444),
    (-0.749, 0.033, None),
    (9.294, 0.526, 1.5385),
    (0.666, 0.76, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.454, None),  # 16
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
lens = build(ROWS, angle=48.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

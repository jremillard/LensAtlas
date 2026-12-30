"""Wide-angle lens, 6 elements, 2.98 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.24167

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (11.826, 0.066101, -0.023738, 0.0093341, -0.0029033, 0.00062541, -8.061e-05, 3.9579e-06, 2.5223e-07, -2.8018e-08),
    3: (13.475, 0.079586, 0.016261, -0.083728, 0.12432, -0.10682, 0.05719, -0.018757, 0.0034229, -0.00026394),
    4: (-1.482, -0.0038006, -0.14735, 0.55257, -1.7356, 3.1746, -3.522, 2.38, -0.89234, 0.14059),
    5: (-54.293, 0.020016, -0.075857, 0.13373, -1.097, 3.927, -7.2881, 7.6505, -4.2381, 0.95052),
    7: (-80.0, -0.032541, -0.1962, 1.0907, -5.265, 14.592, -25.437, 28.374, -20.25, 7.4141),
    8: (-1.7654, 0.079126, -0.63558, 1.9064, -5.0379, 9.7, -12.644, 10.347, -4.7777, 0.94308),
    9: (-33.448, -0.082221, -0.048146, 0.072798, -0.10136, 0.076028, 0.0022455, -0.054346, 0.037953, -0.0082394),
    10: (-27.114, 0.0095585, -0.063569, 0.047596, -0.025461, 0.016856, -0.012686, 0.0064609, -0.0016756, 0.00016649),
    11: (-2.5728, -0.035723, -0.1231, 0.2081, -0.14791, 0.034592, 0.020212, -0.015737, 0.0039121, -0.00034592),
    12: (-0.96578, -0.27347, 0.51694, -0.72793, 0.70052, -0.44065, 0.17606, -0.042486, 0.0056036, -0.00030877),
    13: (-55.704, -0.085157, 0.045628, -0.0089504, -0.0031805, 0.0022606, -0.00057717, 7.7989e-05, -5.554e-06, 1.6475e-07),
    14: (-5.1789, -0.049029, 0.01861, -0.0043592, 0.00063548, -5.9345e-05, 3.5288e-06, -1.2883e-07, 2.6208e-09, -2.2646e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -2.047, None),  # 1
    (-15.915, 0.574, 1.5444),
    (8.177, 1.002, None),
    (2.875, 0.3, 1.5444),
    (5.606, 0.171, None),  # 5
    (0.0, 0.056, None),  # 6: stop
    (-240.528, 0.878, 1.5444),
    (-1.299, 0.02, None),
    (7.05, 0.259, 1.67),
    (2.342, 0.787, None),  # 10
    (-1.933, 0.835, 1.5444),
    (-1.502, 0.158, None),
    (2.835, 1.204, 1.67),
    (1.448, 0.607, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.269, None),  # 16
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
lens = build(ROWS, angle=62.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Wide-angle lens, 6 elements, 2.883 mm, f/2.15. RayOptics 0.9.12.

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
EPD = 1.34093

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (1.7382, 0.14559, -0.063671, 0.028021, -0.0094846, 0.0020877, -0.00026238, 1.4571e-05, 0.0, 0.0),
    3: (28.265, 0.17707, -0.053552, 0.016339, 0.0078331, -0.0095114, 0.0033545, -0.00030642, 0.0, 0.0),
    5: (0.28256, 0.060313, -0.039893, 0.039372, -0.059066, -0.093573, 0.21258, -0.20282, 0.0, 0.0),
    6: (3.1922, 0.015637, -0.036604, -0.22277, 1.0494, -3.326, 4.7674, -3.1087, 0.0, 0.0),
    7: (19.699, -0.048347, -0.05127, -0.043857, 0.24573, -0.88943, 1.2617, -0.6735, 0.0, 0.0),
    8: (1.2541, -0.095765, 0.092951, -0.090276, -0.11997, 0.45857, -0.54374, 0.24196, 0.0, 0.0),
    9: (99.846, -0.28762, 0.1925, -0.18929, 0.18445, -0.1604, 0.11734, -0.036102, 0.00048964, 0.0),
    10: (-85.416, -0.092648, 0.011327, 0.11425, -0.19979, 0.19073, -0.10816, 0.035136, -0.0050681, 0.0),
    11: (-6.7094, -0.10851, 0.082901, -0.035736, 0.063883, -0.075849, 0.046726, -0.016065, 0.0029466, -0.0002247),
    12: (-4.0045, -0.22602, 0.27001, -0.30108, 0.27502, -0.1715, 0.070945, -0.018472, 0.0027009, -0.00016743),
    13: (-12.975, -0.1701, 0.056778, 0.0062218, -0.033308, 0.02377, -0.00884, 0.001796, -0.00016893, 4.073e-06),
    14: (-4.1502, -0.12671, 0.079966, -0.037824, 0.012425, -0.0027809, 0.00041175, -3.8533e-05, 2.0638e-06, -4.8124e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.294, None),  # 1
    (-3.955, 0.364, 1.67),
    (-8.272, 0.93, None),
    (0.0, -0.2, None),  # 4: stop
    (1.594, 0.257, 1.6501),  # 5
    (1.762, 0.331, None),
    (4.126, 0.706, 1.5444),
    (-1.938, 0.289, None),
    (18.73, 0.259, 1.67),
    (4.735, 0.769, None),  # 10
    (-1.932, 0.75, 1.5346),
    (-0.852, 0.242, None),
    (2.148, 0.3, 1.661),
    (0.774, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.168, None),  # 16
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
lens = build(ROWS, angle=54.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

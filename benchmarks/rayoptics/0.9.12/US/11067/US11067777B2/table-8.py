"""Miniature camera lens, 7 elements, 1.04 mm, f/1.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.786388

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.9374, -0.0009867, -0.00025531, -1.0084e-05, 4.1818e-06, -3.565e-08),
    2: (-0.8038, 0.030718, 0.0054729, 0.0050585, 0.00022682, 2.1724e-05),
    3: (-1.0064, -0.0090182, -0.0164, -0.005197, -0.00069776, 0.0),
    4: (10.931, 0.011003, -0.008575, -0.014601, -0.00012939, 0.0),
    5: (14.8354, -0.0073383, -0.020118, -0.030489, -0.007561, 0.0),
    6: (1.2772, 0.0054023, -0.019648, -0.013795, -8.8604e-05, 0.0),
    8: (0.7404, -0.0064492, 0.0032132, 0.0, 0.0, 0.0),
    9: (1.7386, -0.034604, 0.037423, 0.0041085, -0.0048588, 0.0),
    10: (-58.1474, -0.13988, 0.02981, -0.018757, -0.024149, 0.0),
    11: (-9.7478, -0.06721, 0.05802, -0.016165, 0.0042405, 0.0),
    12: (-15.9395, 0.0088915, 0.01682, 0.00033556, 0.0031095, 0.0),
    13: (-3.0517, -0.012747, -0.026313, -0.0015341, 0.0042679, 0.0),
    14: (8.7406, -0.064345, -0.073099, 0.0040312, 0.0018192, 0.0),
    15: (0.0, -0.079815, -0.007582, 0.00035917, 0.0010549, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.2609, 0.25, 1.54),  # 1
    (0.8005, 1.7623, None),
    (2.9758, 0.2172, 1.55),
    (4.9408, 0.3781, None),
    (-7.9388, 0.244, 1.67),  # 5
    (-9.7342, 0.2706, None),
    (0.0, -0.1689, None),
    (2.2072, 0.5935, 1.56),
    (-2.7422, 0.4106, None),
    (2.4442, 0.26, 1.67),  # 10
    (0.9393, 0.0474, None),
    (1.3511, 0.8952, 1.64),
    (-1.5016, 0.2463, None),
    (-3.9863, 0.25, 1.67),
    (5.0304, 0.8438, None),  # 15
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
lens = build(ROWS, angle=63.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

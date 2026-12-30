"""Miniature camera lens, 7 elements, 3.91 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.52552

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.001735334, -0.0003444868, 0.003827549, -0.007766692, 0.002181187, 0.0004846827, -0.0007275807, 0.0, 0.0),
    3: (0.0, -0.09140203, 0.01946475, -0.02974838, 0.1604361, -0.2133355, 0.1136457, -0.02195411, 0.0, 0.0),
    4: (3.851886, -0.08608593, -0.04419597, 0.06410713, 0.124401, -0.2299623, 0.1329466, -0.02547585, 0.0, 0.0),
    5: (-1.437085, 0.02214169, -0.179029, 0.3919986, -0.4789131, 0.3567576, -0.1585439, 0.03302828, 0.0, 0.0),
    6: (0.0, 0.01586151, -0.1572388, 0.1390015, -0.1697977, 0.08703827, -0.0144816, 0.0, 0.0, 0.0),
    7: (0.0, 0.07924553, -0.3915451, 0.855248, -1.229126, 0.943911, -0.3627525, 0.05497884, 0.0, 0.0),
    8: (0.0, 0.007925303, -0.2569864, 0.6885524, -0.8850485, 0.5834002, -0.1794248, 0.0182739, 0.0, 0.0),
    9: (0.0, -0.1355391, 0.122362, -0.2798371, 0.3731677, -0.2683335, 0.1063333, -0.01757133, 0.0, 0.0),
    10: (0.0, -0.2100938, 0.2854368, -0.2643152, 0.1280272, -0.04724373, 0.03245155, -0.0239018, 0.008776053, -0.00116801),
    11: (0.0, -0.265772, 0.1756926, 0.1265331, -0.369254, 0.3434502, -0.1775731, 0.05386509, -0.00892601, 0.000621737),
    12: (-5.639571, 0.04137586, -0.1833764, 0.279801, -0.2630233, 0.136764, -0.04116828, 0.007410175, -0.0007710423, 3.70216e-05),
    13: (-12.45811, 0.2205649, -0.1875235, 0.1427752, -0.112637, 0.05869072, -0.01798207, 0.003164386, -0.0002981312, 1.173233e-05),
    14: (0.0, -0.262073, 0.1935345, -0.1140371, 0.05926052, -0.02163445, 0.004964629, -0.0006820896, 5.128578e-05, -1.625805e-06),
    15: (-6.276503, -0.1475559, 0.1059189, -0.05872802, 0.02256831, -0.005775061, 0.0009610809, -0.0001000364, 5.93429e-06, -1.54266e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.431, None),  # 1
    (1.8564, 0.6989, 1.544),
    (5.941, 0.031, None),
    (4.2834, 0.2248, 1.661),
    (3.4881, 0.39, None),  # 5
    (16.5755, 0.2527, 1.671),
    (8.4564, 0.0704, None),
    (10.1776, 0.4871, 1.535),
    (9.5154, 0.1891, None),
    (3.0, 0.2637, 1.614),  # 10
    (3.1, 0.2218, None),
    (2.7124, 0.457, 1.535),
    (-3.9099, 0.3148, None),
    (15.0, 0.3821, 1.535),
    (1.301, 0.25, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.5192, None),  # 17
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
lens = build(ROWS, angle=38.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

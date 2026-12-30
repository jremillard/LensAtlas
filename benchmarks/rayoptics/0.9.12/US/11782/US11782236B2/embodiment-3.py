"""Wide-angle lens, 6 elements, 3.462 mm, f/1.74. RayOptics 0.9.12.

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
EPD = 1.98966

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-87.466, 0.091613, -0.015564, -0.0043606, 0.0097653, -0.0060939, 0.0019503, -0.00024619, -1.6502e-05, 4.6034e-06),
    3: (-33.666, 0.17212, -0.083393, 0.15543, -0.28643, 0.39931, -0.35757, 0.19718, -0.060583, 0.0080372),
    5: (-1.6853, 0.029163, -0.03045, 0.11387, -0.27325, 0.41483, -0.39675, 0.23128, -0.074608, 0.010257),
    6: (99.0, -0.024345, 0.0040082, -0.036949, 0.095273, -0.14124, 0.1307, -0.07432, 0.024345, -0.0033656),
    7: (-1.9584, -0.0077, -0.0099431, -0.15526, 0.60053, -1.1618, 1.2974, -0.85223, 0.30146, -0.043556),
    8: (1.5485, 0.076614, -0.52601, 0.93859, -1.0506, 0.84826, -0.53176, 0.25063, -0.077435, 0.011457),
    9: (26.048, -0.0021679, -0.46256, 0.57131, -0.29629, -0.028648, 0.12426, -0.058936, 0.0091916, 0.0),
    10: (17.507, -0.033907, -0.071441, 0.015148, 0.085513, -0.10979, 0.064138, -0.017779, 0.0015467, 0.00012188),
    11: (-22.453, -0.032826, 0.035904, -0.088968, 0.11839, -0.1138, 0.074006, -0.028099, 0.0055444, -0.00043998),
    12: (-3.5907, -0.14656, 0.20415, -0.26228, 0.23284, -0.13643, 0.051137, -0.011543, 0.001415, -7.2156e-05),
    13: (-62.788, -0.1012, 0.063953, -0.036614, 0.015057, -0.0040519, 0.00069446, -7.2762e-05, 4.2402e-06, -1.0527e-07),
    14: (-4.4058, -0.05627, 0.025831, -0.009304, 0.0023009, -0.000378, 4.0183e-05, -2.6497e-06, 9.8591e-08, -1.5851e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.134, None),  # 1
    (-5.898, 0.244, 1.5444),
    (-26.943, 0.89, None),
    (0.0, -0.181, None),  # 4: stop
    (2.413, 0.581, 1.5444),  # 5
    (-37.621, 0.445, None),
    (-12.069, 0.528, 1.5444),
    (-2.962, 0.066, None),
    (-9.02, 0.379, 1.661),
    (8.984, 0.327, None),  # 10
    (-5.78, 1.197, 1.5444),
    (-1.155, 0.311, None),
    (2.566, 0.447, 1.5385),
    (0.827, 0.76, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.395, None),  # 16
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

"""Miniature camera lens, 6 elements, 4.299 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.95409

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.40131, 0.0054875, -0.0057657, -0.016701, 0.0024188, -0.0070798, 0.0071176, -0.013038),
    3: (14.275, -0.13902, 0.10205, -0.026998, -0.036121, -0.0048142, -0.0056945, 0.0067324),
    4: (27.15, -0.15639, 0.19265, -0.056332, -0.035761, -0.0027411, 0.0073086, 0.00069318),
    5: (5.1851, -0.028449, 0.071515, -0.036495, 0.014796, -0.029836, 0.042749, -0.03018),
    6: (0.0, -0.044241, -0.025794, -0.016507, -0.021788, 0.019007, -0.027886, 0.02041),
    7: (-0.75641, -0.066458, -0.026168, -0.0070032, 0.0031658, -0.009918, 0.010345, -0.0041254),
    8: (-24.209, -0.12874, 0.077896, -0.0094005, -5.621e-05, 0.0016249, -0.00173, 0.00014503),
    9: (-338.9, -0.11592, 0.060332, -0.0012046, -0.0021949, -0.00035337, 0.00010696, 4.7125e-06),
    10: (-1.906, -0.056562, 0.0021902, -0.00028326, -0.00091489, 0.00059179, -0.00019261, 2.1857e-05),
    11: (-111.44, 0.044936, -0.032135, 0.0088983, -0.0015651, 0.00017755, -1.5672e-05, 8.9567e-07),
    12: (-1.6626, 0.022016, -0.015672, 0.0058251, -0.00098872, 8.987e-05, -4.2233e-06, 7.554e-08),
    13: (-44.839, 0.0053995, -0.008249, 0.0026601, -0.00051119, 5.2692e-05, -2.6701e-06, 5.7e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.942, 0.2, 1.713),  # 1
    (0.0, 0.252, 1.713),  # 2: stop
    (6.155, 0.042, None),
    (6.196, 0.237, 1.7174),
    (2.863, 0.414, None),  # 5
    (12.835, 0.555, 1.5439),
    (-4.705, 0.141, None),
    (-3.663, 0.557, 1.6355),
    (-18.325, 0.384, None),
    (2.648, 0.584, 1.5352),  # 10
    (-26.485, 0.88, None),
    (-1.373, 0.249, 1.5352),
    (-9.108, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.144, None),  # 15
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
lens = build(ROWS, angle=42.28)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

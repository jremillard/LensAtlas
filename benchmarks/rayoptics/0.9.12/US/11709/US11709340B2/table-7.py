"""Miniature camera lens, 7 elements, 3.35 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.80053

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.078655, -0.031978, 0.032307, -0.029629, 0.019703, -0.0092927, 0.0028963, -0.00053486, 4.4569e-05),
    2: (0.0, 0.076453, 0.0072146, -0.039151, 0.065769, -0.062281, 0.034784, -0.011015, 0.001668, -7.435e-05),
    3: (0.0, -0.042985, 0.091848, -0.19043, 0.25421, -0.19127, 0.052514, 0.028047, -0.027269, 0.0084892),
    4: (0.0, -0.068039, 0.054501, -0.12905, 0.26277, -0.33602, 0.25363, -0.10294, 0.017416, 0.0),
    6: (0.0, -0.037644, 0.014703, -0.10322, 0.21992, -0.29227, 0.23645, -0.10855, 0.023952, -0.0013746),
    7: (0.0, -0.025605, -0.093509, 0.28617, -0.66053, 0.93727, -0.82182, 0.43724, -0.12995, 0.016614),
    8: (0.0, -0.078534, 0.087755, -0.31774, 0.85101, -1.3318, 1.3832, -0.91448, 0.33757, -0.052123),
    9: (0.0, 0.098581, -0.54173, 0.83886, -0.79043, 0.54917, -0.27554, 0.089779, -0.016751, 0.0014199),
    10: (0.0, 0.27502, -0.63027, 0.80802, -0.73089, 0.47264, -0.21394, 0.064297, -0.011558, 0.0009417),
    11: (0.0, 0.059026, 0.028549, -0.10943, 0.071323, -0.0073663, -0.012874, 0.0071412, -0.0015439, 0.00012461),
    12: (-1.0, -0.048246, -0.039084, 0.023668, -0.016389, 0.008974, -0.0030535, 0.00060771, -6.3507e-05, 2.6473e-06),
    13: (-1.0, -0.046214, -0.0060988, -0.0090598, 0.01048, -0.0050206, 0.0013731, -0.00021651, 1.815e-05, -6.2425e-07),
    14: (-1.0, -0.21746, 0.066678, -0.015195, 0.0037755, -0.00079443, 0.00010971, -9.0928e-06, 4.1253e-07, -7.9019e-09),
    15: (-1.0, -0.23408, 0.10925, -0.041582, 0.011453, -0.0020953, 0.00024401, -1.7291e-05, 6.7817e-07, -1.128e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.2075, 0.2502, 1.68),  # 1
    (-3.7223, 0.03, None),
    (1.9952, 0.529, 1.55),
    (5.6948, 0.1639, None),
    (0.0, 0.316, None),  # 5
    (4.565, 0.5032, 1.55),
    (-21.1782, 0.5759, None),
    (-1.7477, 0.22, 1.68),
    (-3.4036, 0.0514, None),
    (48.4687, 0.5716, 1.55),  # 10
    (-3.2926, 0.1224, None),
    (2.6808, 0.5361, 1.67),
    (2.4429, 0.2464, None),
    (2.0391, 0.5208, 1.54),
    (1.2814, 0.4576, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.0781, None),  # 17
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
lens = build(ROWS, angle=41.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

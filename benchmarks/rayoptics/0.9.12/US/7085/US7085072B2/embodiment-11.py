"""Zoom lens, 8 elements, 3.333 to 9.0614 mm, f/2.8 to 5.1198. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d8, d14, d20
    1: (1.13294, 8.76455, 1.29551, 0.5),
    2: (3.42982, 3.08141, 4.68177, 0.5),
    3: (1.57338, 0.85, 8.76961, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0015287, -1.2472e-05, 5.4883e-07),
    4: (0.0, -0.00081458, 2.3177e-05, 1.6322e-06),
    5: (0.0, -0.00047517, 2.2207e-05, 1.8789e-06),
    6: (0.0, 0.00031788, -1.0775e-05, -5.5304e-08),
    8: (0.0, 0.00018445, -1.5848e-05, 1.3933e-06),
    10: (0.0, -0.00046799, -7.1673e-06, 4.9509e-06),
    11: (0.0, 0.0016257, 7.1053e-06, -8.9714e-06),
    12: (0.0, -0.00060984, 6.3349e-05, -2.5095e-05),
    14: (0.0, -0.00040945, 0.00023153, -1.8233e-05),
    15: (0.0, -0.0018969, 0.00046283, 2.0204e-06),
    16: (0.0, 0.010353, -0.00020638, 7.729e-05),
}  # fmt: skip


def rows(d5, d8, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-6.28, 3.5, 1.8061),  # 1
        (0.0, 3.5, 1.8061),
        (0.0, 0.47, None),
        (38.81, 1.2, 1.762),
        (-20.94, d5, None),  # 5
        (-7.08, 0.85, 1.4875),
        (12.24, 1.18, 1.7552),
        (169.86, d8, None),
        (0.0, 0.1, None),
        (5.05, 1.68, 1.6204),  # 10
        (-8.69, 0.1, None),
        (34.0, 1.3, 1.744),
        (-6.12, 2.9, 1.7215),
        (3.67, d14, None),
        (-73.57, 3.91, 1.4875),  # 15
        (-3.2, 0.11, None),
        (0.0, 1.44, 1.5477),
        (0.0, 0.2, None),
        (0.0, 0.6, 1.5163),
        (0.0, d20, None),  # 20
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

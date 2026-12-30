"""Zoom lens, 15 elements, 28.8 to 194.001 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d28
    1: (1.5, 8.2306, 43.4664, 21.1458, 50.893068),
    2: (27.0603, 10.6283, 18.2124, 8.5565, 77.27093),
    3: (48.2785, 11.2283, 7.4043, 3.685, 90.074456),
    4: (56.6649, 11.8283, 1.75, 1.7, 91.98118),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.2776, 5.0309e-07, -9.02122e-10, 1.8481e-12, -1.2671e-15),
    21: (0.4967, -4.7622e-06, -7.5477e-10, -1.3935e-12, -5.6857e-16),
}  # fmt: skip


def rows(d6, d11, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (117.1024, 1.5, 1.92286),  # 1
        (80.6231, 1.0, None),
        (80.2776, 10.58, 1.603),
        (-717.9301, 0.1, None),
        (76.6585, 4.4, 1.6516),  # 5
        (131.184, d6, None),
        (188.4345, 1.2, 1.8042),
        (30.4799, 7.92, None),
        (-249.2295, 0.9, 1.7725),
        (53.8578, 3.94, 1.84666),  # 10
        (0.0, d11, None),
        (-44.0313, 1.0, 1.6228),
        (51.805, 3.28, 1.84666),
        (221.8299, d14, None),
        (0.0, 0.7, None),  # 15
        (77.7674, 3.45, 1.59319),
        (-1048.4714, 0.1, None),
        (53.49, 8.33, 1.49782),
        (-51.9829, 1.0, 1.835),
        (0.0, d20, None),  # 20
        (303.6197, 3.0, 1.755),
        (-98.6602, 3.6, None),
        (133.343, 13.0, 1.603),
        (-44.7587, 0.1, None),
        (-117.7427, 7.0, 1.8061),  # 25
        (46.8016, 6.47, None),
        (349.8673, 3.56, 1.8042),
        (-96.9906, d28, None),  # 28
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))

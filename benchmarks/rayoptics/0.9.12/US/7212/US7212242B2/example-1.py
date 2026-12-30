"""Zoom lens, 6 elements, 5.20857 to 16.19691 mm, f/2.5577 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d11, d13
    1: (18.99871, 3.77564, 2.44254),
    2: (7.84626, 8.60826, 1.88102),
    3: (1.45849, 15.35061, 1.8551),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00020473, -6.7749e-08, -7.7201e-08, 3.8688e-10),
    8: (0.0, -0.00016034, -1.707e-05, 8.1032e-07, -7.1759e-08),
    11: (0.0, 0.0019918, 6.2296e-05, 1.1863e-05, -1.3691e-07),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (26.2927, 0.8, 1.8061),  # 1
        (9.0883, 0.6148, None),
        (14.1944, 0.8334, 1.7725),
        (6.9111, 2.8837, None),
        (10.5856, 1.7959, 1.84666),  # 5
        (20.0441, d6, None),
        (0.0, 0.8, None),
        (5.4545, 3.7931, 1.72916),
        (-20.9087, 0.0998, None),
        (47.4258, 0.8, 1.84666),  # 10
        (6.1276, d11, None),
        (18.7959, 1.4434, 1.72916),
        (551.0655, d13, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 17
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

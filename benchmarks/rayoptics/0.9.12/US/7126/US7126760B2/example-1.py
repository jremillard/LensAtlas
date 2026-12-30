"""Zoom lens, 15 elements, 4.627 to 51.524 mm, f/1.668 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d7, d14, d22, d27, d30
    1: (1.0, 35.0, 12.4, 2.0, 2.712505),
    2: (27.555, 8.445, 9.341, 5.059, 2.712636),
    3: (34.0, 2.0, 11.388, 3.012, 2.712383),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (2.01718, 4.00028e-05, 1.19781e-07, 6.55685e-10),
    11: (2.01718, -4.00028e-05, -1.19781e-07, -6.55685e-10),
    16: (-0.0871014, -1.42231e-05, -1.42761e-08, 0.0),
    17: (-0.0871014, 1.42231e-05, 1.42761e-08, 0.0),
    26: (-1.32903, -2.6955e-05, 6.30125e-08, 0.0),
    27: (-1.32903, 2.6955e-05, -6.30125e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-460.108, 3.0, 1.84665),  # 1
        (64.271, 8.4, 1.49699),
        (-172.755, 0.2, None),
        (96.854, 4.8, 1.806),
        (-724.368, 0.2, None),  # 5
        (41.47, 5.7, 1.83499),
        (114.513, d7, None),
        (114.513, 1.0, 1.83499),
        (9.51, 6.0, None),
        (-25.541, 1.35, 1.60602),  # 10
        (25.541, 1.35, None),
        (28.161, 4.0, 1.84665),
        (-21.343, 1.0, 1.83401),
        (0.0, d14, None),
        (0.0, 2.5, None),  # 15
        (24.425, 3.5, 1.5145),
        (-24.425, 0.8, None),
        (0.0, 1.0, 1.80518),
        (60.0, 3.5, None),
        (-23.384, 1.0, 1.6968),  # 20
        (23.384, 1.6, 1.84665),
        (0.0, d22, None),
        (25.658, 3.5, 1.49699),
        (-25.658, 1.0, 1.84665),
        (54.731, 1.0, None),  # 25
        (17.728, 4.5, 1.60602),
        (-17.728, d27, None),
        (0.0, 20.0, 1.58913),
        (0.0, 3.0, 1.51633),
        (0.0, d30, None),  # 30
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

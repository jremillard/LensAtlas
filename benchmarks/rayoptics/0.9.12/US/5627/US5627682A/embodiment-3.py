"""Zoom lens, 15 elements, 9 to 71.9 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.45  # no value depends on it

POSITIONS = {  # d7, d13, d16, d28
    1: (1.4, 16.3007, 22.4529, 13.92017),
    2: (18.3336, 3.1548, 18.6652, 13.92016),
    3: (26.4559, 12.6977, 1.0, 13.92003),
}

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 8.3612e-06, 1.3128e-08),
    18: (0.0, -1.8313e-05, -4.5662e-08),
    26: (0.0, 0.0001701, 7.5527e-08),
}  # fmt: skip


def rows(d7, d13, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (403.4986, 2.1, 1.84666),  # 1
        (83.8074, 5.82, 1.618),
        (-232.5669, 0.1, None),
        (63.3505, 4.1, 1.497),
        (-1692.5589, 0.1, None),  # 5
        (35.0932, 4.8, 1.497),
        (107.9306, d7, None),
        (-373.0576, 1.2, 1.72916),
        (12.7013, 4.7751, None),
        (-44.6535, 1.2, 1.741),  # 10
        (66.8377, 0.1, None),
        (23.8103, 2.3, 1.80518),
        (-240.8486, d13, None),
        (-45.4237, 1.2, 1.72916),
        (26.0782, 1.6, 1.7552),  # 15
        (56.5259, d16, None),
        (0.0, 1.0, None),
        (16.1803, 2.8, 1.618),
        (-329.1617, 0.1, None),
        (14.0395, 4.177, 1.6516),  # 20
        (39.1906, 0.8, 1.68893),
        (13.6452, 0.5176, None),
        (15.3523, 3.9381, 1.6516),
        (308.9664, 0.3994, None),
        (-44.3779, 1.004, 1.7847),  # 25
        (12.1916, 2.5836, None),
        (40.6779, 1.8, 1.744),
        (-20.4704, d28, None),  # 28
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

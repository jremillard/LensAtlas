"""Zoom lens, 8 elements, 52.5 to 9.25 mm, f/2.34 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d18
    1: (26.846, 1.5, 6.0, 6.0, 10.349394),
    2: (12.599, 15.747, 2.557, 9.443, 10.349885),
    3: (1.0, 27.346, 5.679, 6.321, 10.349903),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -1.9527e-05, -1.0374e-07, 1.1782e-08),
    11: (0.0, -2.1619e-05, -4.3525e-08, -8.2218e-10),
    15: (0.0, -0.00011658, 1.4494e-07, 7.5439e-10),
}  # fmt: skip


def rows(d4, d9, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (34.087, 1.4, 1.84666),  # 1
        (21.366, 1.5, None),
        (23.552, 4.9, 1.713),
        (-162.167, d4, None),
        (66.096, 1.0, 1.7725),  # 5
        (13.539, 2.5, None),
        (-17.192, 1.0, 1.7425),
        (26.401, 2.3, 1.84666),
        (-88.943, d9, None),
        (0.0, d10, None),  # 10
        (14.459, 4.5, 1.7725),
        (285.252, 4.0, None),
        (-30.961, 1.5, 1.84666),
        (24.495, 1.6, None),
        (27.528, 4.5, 1.713),  # 15
        (-15.948, d16, None),
        (0.0, 4.0, 1.5168),
        (0.0, d18, None),  # 18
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

"""Zoom lens, 14 elements, 17.55 to 53.4 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d12, d18, d25
    1: (42.5036, 3.377, 16.5271, 38.74848),
    2: (13.0717, 17.2945, 10.3755, 43.13667),
    3: (1.7576, 29.7755, 3.1704, 51.8565),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.3841e-06, -1.4696e-09, 1.7483e-11, -3.1428e-14, 2.2738e-17),
    6: (0.0, -1.051e-08, -4.1186e-10, 1.2138e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (70.005, 2.5, 1.796681),  # 1
        (23.6632, 22.6015, None),
        (-53.0877, 1.3, 1.56907),
        (147.3487, 3.1049, 1.80518),
        (-247.1033, d5, None),  # 5
        (101.4149, 4.3103, 1.6779),
        (-109.1898, 0.1, None),
        (140.9023, 1.0, 1.84666),
        (35.0192, 6.0, 1.618),
        (0.0, 1.0, None),  # 10
        (46.8922, 4.7772, 1.804),
        (1488.0121, d12, None),
        (0.0, 1.4911, None),
        (1187.0445, 4.0, 1.84666),
        (-24.5906, 1.0, 1.804),  # 15
        (193.7074, 1.7281, None),
        (-35.6829, 2.0, 1.804),
        (101.5499, d18, None),
        (-183.6244, 5.0, 1.49782),
        (-27.0329, 0.1, None),  # 20
        (164.3441, 3.9943, 1.618),
        (-88.5316, 0.1, None),
        (50.7138, 5.3451, 1.49782),
        (-33.3941, 1.0, 1.84666),
        (-315.0653, d25, None),  # 25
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

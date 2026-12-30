"""Zoom lens, 13 elements, 4.658 to 55.3 mm, f/2.84 to 2.832. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d12, d18, d22, d24
    1: (0.7, 27.5, 7.5, 2.0, 2.614547),
    2: (20.736, 7.464, 4.155, 5.345, 2.614233),
    3: (26.5, 1.7, 7.44, 2.06, 2.614768),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.000123365, -1.24521e-06, 3.0633e-08, -1.68776e-09),
    14: (-0.345053, -0.000255575, 2.2932e-06, -6.14819e-07, 4.25557e-09),
    15: (-2.50386, -8.71189e-05, 5.71117e-07, -4.7271e-07, 0.0),
    22: (-183.155, -0.00021634, 1.48111e-05, -3.17582e-07, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (52.574, 1.3, 1.84666),  # 1
        (29.062, 6.0, 1.48749),
        (-428.263, 0.15, None),
        (28.204, 3.8, 1.7725),
        (93.817, d5, None),  # 5
        (93.817, 0.7, 1.8061),
        (6.295, 3.55, None),
        (-20.692, 0.7, 1.6968),
        (100.0, 0.2, None),
        (27.934, 2.5, 1.84666),  # 10
        (-13.282, 1.0, 1.66547),
        (79.253, d12, None),
        (0.0, 1.65, None),
        (9.655, 2.5, 1.60602),
        (-19.001, 2.35, None),  # 15
        (19.879, 1.3, 1.48749),
        (-700.0, 0.7, 1.84666),
        (8.208, d18, None),
        (11.189, 1.7, 1.6968),
        (700.0, 1.0, 1.80518),  # 20
        (36.974, 1.8, 1.60602),
        (-38.063, d22, None),
        (0.0, 2.7, 1.51633),
        (0.0, d24, None),  # 24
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

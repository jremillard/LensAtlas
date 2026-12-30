"""US6791629B2: projection television lens, 77.536 mm, F/1.23, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d12
    1: (818.2, 30.819, -0.00040704),
    2: (712.57, 31.589, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.2265e-06, -2.3882e-09, -6.4006e-13, 1.4984e-15, -5.8274e-19, 6.8878e-23),
    2: (0.0, -3.6048e-07, -2.7724e-09, 1.5192e-13, 1.1811e-15, -5.1374e-19, 7.0884e-23),
    7: (0.0, -7.3999e-07, -4.0344e-10, 2.7663e-12, -3.5022e-15, 4.4633e-18, -2.1176e-21),
    8: (0.0, 7.229e-07, -6.1251e-11, -1.3445e-14, 3.3606e-15, -1.8271e-18, 3.2661e-23),
    9: (0.0, -4.7004e-06, 1.7256e-08, -3.4844e-11, 3.7322e-14, -1.98e-17, 3.8942e-21),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (53.774, 5.0, 1.49378),  # 1
        (56.183, 27.79806, None),
        (0.0, -1.0, None),
        (66.5924, 21.0, 1.59142),
        (-171.5276, 13.30545, None),  # 5
        (0.0, 4.17071, None),
        (-400.0, 6.0, 1.49378),
        (-87.9944, d8, None),
        (-43.0597, 4.0, 1.49378),
        (-45.0, 9.0, 1.4374),  # 10
        (0.0, 14.1, 1.56301),
        (-350.0, d12, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

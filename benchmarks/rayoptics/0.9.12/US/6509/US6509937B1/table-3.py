"""US6509937B1: projection television lens, 76.401 mm, F/1.22, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (730.73, 25.213, 0.0001964),
    2: (835.72, 24.544, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.3429e-06, -6.4068e-10, -4.1106e-13, 7.8921e-17, 1.305e-19, -3.6454e-23),
    2: (0.41383, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 1.1907e-06, 9.3962e-10, -3.4688e-13, 2.0027e-17, 8.3473e-20, -5.7693e-23),
    4: (0.0, 3.0126e-07, 2.0676e-10, -3.6864e-13, 5.5455e-18, 2.1647e-19, -9.3742e-23),
    8: (0.0, -3.7448e-07, -1.992e-09, 5.164e-12, -5.3193e-15, 3.4478e-18, -1.0395e-21),
    9: (0.0, 2.1319e-07, 2.7527e-09, -5.2754e-12, 8.8287e-15, -5.9966e-18, 1.7092e-21),
    10: (0.0, -4.5889e-06, 1.6253e-08, -3.1557e-11, 3.6166e-14, -2.2102e-17, 5.6074e-21),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (69.245, 9.0, 1.49378),  # 1
        (75.2381, 12.14395, None),
        (-464.1651, 10.0, 1.49378),
        (-253.4752, 1.0, None),
        (63.6187, 22.0, 1.59142),  # 5
        (-203.9104, 11.33472, None),
        (0.0, 5.4, None),
        (-534.2289, 10.0, 1.49378),
        (-99.9266, d9, None),
        (-40.042, 4.0, 1.49378),  # 10
        (-45.0, 9.0, 1.432),
        (0.0, 14.1, 1.56199),
        (-350.0, d13, None),  # 13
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

"""Zoom lens, 9 elements, 6.68 to 50.4 mm, f/1.64 to 1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d20
    1: (24.856, 1.4, 7.0, 6.0, 5.739321),
    2: (12.872, 13.384, 3.95, 9.05, 5.734878),
    3: (1.0, 25.257, 6.835, 6.165, 5.734751),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -4.408e-05, -4.2786e-07, 8.3096e-09, -1.7642e-10, 5.894e-13),
    18: (0.0, 0.00025983, 5.6984e-06, -2.0856e-07, 5.5977e-09, -3.7559e-11),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (52.45, 1.3, 1.84666),  # 1
        (28.316, 5.7, 1.6968),
        (168.43, 0.1, None),
        (30.094, 3.7, 1.72),
        (87.126, d5, None),  # 5
        (79.486, 0.9, 1.7545),
        (8.574, 4.1, None),
        (-97.831, 0.9, 1.6968),
        (15.963, 1.4, None),
        (14.603, 2.7, 1.7985),  # 10
        (34.308, d11, None),
        (0.0, d12, None),
        (10.318, 5.5, 1.618),
        (334.622, 1.2, None),
        (82.198, 1.2, 1.8335),  # 15
        (14.841, 1.7, None),
        (11.22, 3.5, 1.60311),
        (-291.531, d18, None),
        (0.0, 4.0, 1.5168),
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

"""Zoom projection lens, 4 elements, 21.1367 to 23.1736 mm, f/2.64 to 2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8
    1: (22.17632, 25.544),
    2: (19.713044, 26.215),
    3: (17.553881, 26.861),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.27771, -7.47e-05, -2.29e-07, 2.6e-09, -5.71e-12, -2.02e-14, 1.19e-16, -1.62e-19),
    2: (-0.75648, -0.00018, -7.48e-07, 5.02e-09, 4.42e-11, -8.83e-13, 4.79e-15, -9.41e-18),
    5: (1.123433, -0.00011, -1.22e-06, -5.44e-08, 4.79e-09, -1.5e-10, 0.0, 0.0),
    6: (28.72098, 3.21e-05, -5.91e-07, 2.04e-08, -2.43e-10, -6.5e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (13.69428, 4.595745, 1.52467),  # 1
        (7.444151, d2, None),
        (25.42443, 4.37612, 1.772499),
        (-163.263, 13.2237, None),
        (-14.1112, 0.652145, 1.84663),  # 5
        (104.4594, 0.807832, None),
        (136.4019, 5.641069, 1.788001),
        (-11.057, d8, None),  # 8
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

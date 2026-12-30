"""Zoom lens, 8 elements, 24.7 to 48.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d16
    1: (21.5007, 0.0, 38.2274),
    2: (9.2658, 5.8608, 42.319),
    3: (1.099, 9.8608, 51.3635),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.1243e-06, 8.1922e-09, 2.4302e-11, 6.2192e-14),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (64.926, 1.8, 1.64),  # 1
        (19.426, 4.35, None),
        (40.099, 2.0, 1.713),
        (19.352, 11.0, None),
        (27.036, 2.65, 1.80458),  # 5
        (37.267, d6, None),
        (31.83, 3.0, 1.66755),
        (-205.378, 4.4, None),
        (18.742, 5.0, 1.6228),
        (-320.505, 0.5, None),  # 10
        (-67.481, 4.5, 1.86074),
        (17.623, 1.0, None),
        (37.964, 1.1, 1.84042),
        (15.381, 4.8, 1.59507),
        (-27.223, d15, None),  # 15
        (0.0, d16, None),  # 16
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

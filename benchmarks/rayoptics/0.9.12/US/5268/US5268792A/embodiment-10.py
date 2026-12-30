"""Compact zoom lens for 35 mm film, f = 29 to 38.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d8, d10
    1: (5.906, 0.137, 16.8, 6.0),
    2: (4.562, 7.453, 6.262, 16.538),
    3: (5.267, 2.985, 12.412, 10.389),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -9.612e-05, -1.974e-06, 3.889e-08, -7.506e-10),
}  # fmt: skip


def rows(d2, d7, d8, d10):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-18.012, 1.0, 1.80831),  # 1
        (474.104, d2, None),
        (58.005, 2.7, 1.57829),
        (-19.016, 0.2, None),
        (13.636, 3.0, 1.48914),  # 5
        (-20.931, 2.5, 1.81265),
        (-104.385, d7, None),
        (0.0, d8, None),
        (-10.036, 1.2, 1.49354),
        (-23.395, d10, None),  # 10
        (0.0, 4.999, None),  # 11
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

"""Zoom projector lens 97 to 187 mm, F/6.6, with plastic aspheres, for a flat display. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15
    1: (106.6248, 0.1786),
    2: (7.8222, 98.9813),
    3: (43.2807, 40.3244),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 5.7724e-07, 7.3907e-11, 5.2397e-14, -2.2704e-17, 1.0569e-21, 3.2716e-24),
    4: (-1.0, -4.4325e-07, -2.7693e-10, 2.583e-13, -9.2185e-17, -4.4867e-20, 1.7037e-23),
    8: (0.0, -3.84e-07, -4.1832e-11, -3.9682e-14, -4.3311e-17, -1.2823e-20, 2.5134e-23),
    14: (0.0, -2.919e-07, -3.9975e-11, -1.2051e-14, -5.6163e-18, 5.8932e-21, -3.3636e-24),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.69681, None),  # 1
        (100.0, 8.3, 1.49354),
        (42.8438, 28.57154, None),
        (-110.0461, 5.0, 1.49354),
        (629.1417, 0.53389, None),  # 5
        (82.9746, 11.09166, 1.79179),
        (154.6644, d7, None),
        (143.5025, 21.5, 1.49354),
        (1314.553, 28.69805, None),
        (-83.7371, 8.6, 1.7231),  # 10
        (277.7317, 0.3, None),
        (142.3509, 22.30458, 1.49354),
        (-65.7208, 0.3, None),
        (722.7241, 9.5, 1.49354),
        (-149.5103, d15, None),  # 15
        (0.0, 5.0, 1.52458),
        (0.0, -100.0, None),
        (0.0, 324.991, None),  # 18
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

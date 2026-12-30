"""Zoom lens, 12 elements, 9.013 to 71.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d11, d15, d22
    1: (1.5, 36.5422, 9.7755, 14.741844),
    2: (21.49, 16.5616, 6.5681, 17.948454),
    3: (36.093, 2.0017, 10.8647, 13.621993),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -2.6231e-05, -7.9602e-08, -2.1577e-11),
    16: (0.0, -6.4532e-05, -6.5869e-08, -1.3014e-10),
}  # fmt: skip


def rows(d5, d11, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (65.1572, 1.8, 1.85504),  # 1
        (41.7949, 5.3, 1.6052),
        (-554.2452, 0.1, None),
        (40.876, 3.8039, 1.49845),
        (120.1971, d5, None),  # 5
        (-817.2662, 1.0, 1.62032),
        (11.8578, 4.4098, None),
        (-24.127, 1.0, 1.62032),
        (58.0078, 0.2, None),
        (24.7087, 2.8, 1.84281),  # 10
        (72.8448, d11, None),
        (0.0, 1.1, None),
        (14.9806, 4.2686, 1.6052),
        (-83.268, 0.8091, 1.64419),
        (35.0842, d15, None),  # 15
        (30.2694, 2.608, 1.65425),
        (261.4063, 0.1, None),
        (34.2721, 1.0, 1.74706),
        (16.0616, 5.2039, 1.62032),
        (-28.6026, 0.1, None),  # 20
        (18.6835, 1.8251, 1.63004),
        (11.5369, d22, None),  # 22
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

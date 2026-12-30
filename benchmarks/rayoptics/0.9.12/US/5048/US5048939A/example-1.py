"""Zoom lens, 11 elements, 9 to 49.6 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d10, d12, d23
    1: (0.54, 16.2, 4.98, 1.460702),
    2: (15.42, 1.92, 4.38, 1.461396),
    3: (18.24, 2.52, 0.95, 1.47089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.2439, -6.699e-05, 1.5041e-08, 1.9326e-09, -1.8537e-11),
    21: (-79.747, 2.9723e-05, -6.0889e-08, -1.7263e-09, 1.1177e-10),
}  # fmt: skip


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (53.6, 0.9, 1.8467),  # 1
        (28.92, 6.5, 1.5891),
        (-97.39, 0.2, None),
        (24.91, 3.2, 1.5891),
        (54.74, d5, None),  # 5
        (23.4, 0.85, 1.7432),
        (9.91, 3.41, None),
        (-15.28, 0.85, 1.7432),
        (10.79, 2.72, 1.8467),
        (353.0, d10, None),  # 10
        (-16.06, 0.85, 1.7234),
        (-71.54, d12, None),
        (15.43, 3.7, 1.5891),
        (-78.11, 0.84, None),
        (0.0, 3.2, None),  # 15
        (16.31, 4.0, 1.713),
        (-71.84, 0.3, None),
        (35.6, 0.85, 1.8052),
        (9.289, 1.3, None),
        (12.53, 3.4, 1.5891),  # 20
        (-55.83, 11.0, None),
        (0.0, 5.78, 1.5231),
        (0.0, d23, None),  # 23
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

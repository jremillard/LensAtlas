"""Zoom projection lens, 12 elements, 34.8 to 44.9 mm, f/2.05 to 2.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d20, d22, d30
    1: (14.21, 8.75, 8.2, 0.5, 10.5, 0.7973577),
    2: (1.04, 9.51, 10.41, 10.7, 10.5, 0.8008113),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-3.263, -9.545e-07, 5.148e-11, -1.92e-12),
}  # fmt: skip


def rows(d6, d11, d15, d20, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (92.123, 1.6, 1.582),  # 1
        (23.735, 6.86, None),
        (-78.978, 1.5, 1.487),
        (54.486, 0.27, None),
        (39.218, 4.03, 1.806),  # 5
        (570.446, d6, None),
        (69.8324, 3.21, 1.785),
        (-202.415, 0.15, None),
        (53.569, 5.08, 1.827),
        (-42.304, 1.35, 1.847),  # 10
        (908.451, d11, None),
        (320.798, 2.24, 1.834),
        (-62.162, 0.15, None),
        (353.026, 0.95, 1.587),
        (21.684, d15, None),  # 15
        (-16.6, 1.54, 1.728),
        (62.664, 9.28, 1.487),
        (-24.65, 0.15, None),
        (-243.406, 4.56, 1.658),
        (-38.017, d20, None),  # 20
        (83.906, 5.69, 1.744),
        (-85.397, d22, None),
        (0.0, 27.0, 1.516),
        (0.0, 0.0, None),
        (0.0, 0.2, 1.5),  # 25
        (0.0, 0.0, None),
        (0.0, 1.1, 1.52),
        (0.0, 0.0, None),
        (0.0, 1.2, 1.46),
        (0.0, d30, None),  # 30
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
print(json.dumps(out))

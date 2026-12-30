"""Zoom lens, 22 elements, 8.75 to 127 mm, f/1.72 to 2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d9, d17, d20
    1: (0.5664, 41.3281, 7.2725),
    2: (30.164, 7.653, 11.35),
    3: (39.6122, 5.7641, 3.7907),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.9124e-07, 3.2071e-11, -1.8226e-14),
}  # fmt: skip


def rows(d9, d17, d20):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (-241.699, 1.9, 1.80518),  # 1
        (173.651, 0.77, None),
        (155.343, 0.03, 1.49521),
        (155.343, 11.1, 1.43875),
        (-118.36, 7.17, None),  # 5
        (104.479, 9.2, 1.59319),
        (-283.903, 0.1, None),
        (47.144, 8.1, 1.59319),
        (175.721, d9, None),
        (119.623, 0.9, 1.90265),  # 10
        (12.045, 5.7, None),
        (-41.136, 3.6, 1.86074),
        (-13.2, 0.9, 1.7481),
        (41.306, 0.1, None),
        (21.702, 4.4, 1.6175),  # 15
        (-281.786, 1.0, 1.84042),
        (125.259, d17, None),
        (-25.48, 0.9, 1.80411),
        (48.765, 2.6, 1.86074),
        (-191.637, d20, None),  # 20
        (-65.937, 2.95, 1.4645),
        (-30.749, 0.1, None),
        (63.117, 4.1, 1.4645),
        (-115.594, 0.1, None),
        (57.813, 7.1, 1.4645),  # 25
        (-37.21, 1.2, 1.86994),
        (-83.331, 36.88, None),
        (37.021, 6.4, 1.4645),
        (-55.587, 0.7, None),
        (-76.62, 1.0, 1.86994),  # 30
        (28.748, 6.9, 1.4645),
        (-52.949, 0.1, None),
        (154.781, 5.5, 1.50137),
        (-26.926, 1.0, 1.84042),
        (-91.574, 0.1, None),  # 35
        (29.882, 4.6, 1.4645),
        (-506.12, 10.0, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.5168),
        (0.0, 1.23, None),  # 40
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

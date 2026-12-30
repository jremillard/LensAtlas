"""Zoom lens, 12 elements, 8.13 to 80 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d11, d15, d20, d24
    1: (1.5, 55.052, 2.707, 0.1, 3.658422),
    2: (33.071, 23.48, 1.397, 1.416, 3.649934),
    3: (54.549, 2.0, 1.977, 0.844, 3.647469),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -3.8676e-05, 1.6576e-08, -4.0075e-11),
    21: (0.0, 1.4712e-05, 1.6441e-07, -1.9954e-10),
}  # fmt: skip


def rows(d5, d11, d15, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (88.2065, 1.8, 1.85504),  # 1
        (59.7838, 5.8, 1.57098),
        (-550.259, 0.1, None),
        (56.109, 3.8, 1.4572),
        (155.1498, d5, None),  # 5
        (819.7789, 1.0, 1.62032),
        (22.0124, 6.3499, None),
        (-29.6409, 1.0, 1.69979),
        (29.6976, 0.2, None),
        (29.0354, 2.0, 1.84281),  # 10
        (146.007, d11, None),
        (0.0, 1.1, None),
        (33.5424, 6.9327, 1.57098),
        (-14.238, 1.0, 1.76651),
        (-43.0482, d15, None),  # 15
        (31.0185, 5.17, 1.57098),
        (-45.9716, 0.1, None),
        (15.5957, 1.0, 1.88814),
        (10.1763, 4.5724, 1.6052),
        (-18506.0, d20, None),  # 20
        (10.7535, 1.2335, 1.88814),
        (6.3488, 7.3568, None),
        (0.0, 5.0, 1.51825),
        (0.0, d24, None),  # 24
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

"""Zoom lens, 9 elements, 9 to 54.01 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d9, d11, d20
    1: (1.486, 9.199, 36.03, 0.198808),
    2: (24.028, 13.84, 8.848, 0.1969279),
    3: (36.755, 3.265, 6.694, 0.1889027),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (-82.1789, 0.00028241, 9.7555e-06, -1.2876e-07),
}  # fmt: skip


def rows(d5, d9, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (160.7559, 2.0, 1.80518),  # 1
        (53.123, 6.8798, 1.56965),
        (-159.5377, 0.1525, None),
        (40.0188, 3.75, 1.6935),
        (110.2089, d5, None),  # 5
        (64.7382, 0.7001, 1.883),
        (16.7474, 5.4998, None),
        (-20.8535, 2.4046, 1.6968),
        (-378.9036, d9, None),
        (-69.3141, 2.0, 1.84666),  # 10
        (-35.6896, d11, None),
        (0.0, 3.4528, None),
        (8.7239, 7.2235, 1.7495),
        (-42.6034, 0.4864, None),
        (-19.0714, 0.32, 1.84666),  # 15
        (7.2279, 1.5491, None),
        (8.3551, 2.2, 1.60311),
        (-57.2729, 0.438, None),
        (0.0, 23.819, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

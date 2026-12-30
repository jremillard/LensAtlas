"""Zoom projection television lens with gap for a mirror, 38.8 to 43.2 mm F/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d8, d16, d18
    1: (510.2204, 103.0, 4.0, 18.26, 16.45781),
    2: (511.1791, 87.0, 20.0, 22.01, 16.45256),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (90.479412, -9.43206e-09, 2.89802e-11, 5.47844e-15, 5.66579e-18),
    16: (-2000.0, 2.4638e-07, 3.80317e-11, 2.06938e-14, 3.67889e-18),
}  # fmt: skip


def rows(d6, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (223.60991, 18.0, 1.6968),  # 1
        (815.85357, 0.2, None),
        (218.87795, 5.0, 1.61293),
        (60.82318, 21.82, None),
        (427.20443, 4.0, 1.63854),  # 5
        (78.31506, d6, None),
        (1842.49361, 14.0, 1.80518),
        (-120.09981, d8, None),
        (0.0, 62.6, None),
        (-74.15737, 3.0, 1.80518),  # 10
        (112.57176, 26.0, 1.713),
        (-63.64452, 0.2, None),
        (173.92879, 23.0, 1.6779),
        (-137.9121, 0.2, None),
        (-519.52669, 3.0, 1.49154),  # 15
        (-1100.36498, d16, None),
        (0.0, 71.0, 1.5168),
        (0.0, d18, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

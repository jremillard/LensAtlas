"""Zoom lens, 11 elements, 37.2 to 25.4 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d23
    1: (2.0, 26.366, -0.000716),
    2: (24.439, 14.089, -0.000703),
    3: (54.122, 3.0, -0.000665),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -9.6238e-06, -4.0048e-09, 7.4716e-12, -1.9054e-14),
    19: (0.0, 2.3817e-06, 3.7614e-09, -5.6197e-12, 8.1501e-15),
}  # fmt: skip


def rows(d6, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-122.391, 4.0, 1.62041),  # 1
        (28.587, 8.0, None),
        (79.819, 3.0, 1.493),
        (44.75, 16.0, None),
        (284.527, 7.5, 1.60311),  # 5
        (-59.73, d6, None),
        (-1012.258, 3.2, 1.80518),
        (102.609, 7.0, 1.713),
        (-148.786, 0.3, None),
        (100.07, 4.5, 1.6968),  # 10
        (-805.309, d11, None),
        (0.0, 2.0, None),
        (-62.697, 3.0, 1.7725),
        (36.443, 6.5, 1.80741),
        (-118.994, 38.0, None),  # 15
        (-2257.387, 3.5, 1.84666),
        (46.047, 3.8, None),
        (93.18, 7.5, 1.493),
        (-78.917, 0.3, None),
        (76.222, 14.0, 1.4931),  # 20
        (-38.531, 11.396, None),
        (0.0, 73.0, 1.5168),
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

"""Zoom lens, 9 elements, 39.32 to 106.37 mm, f/3.87 to 8.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d12, d18
    1: (0.8, 3.45, 12.91, 6.875947),
    2: (3.7, 6.88, 5.9, 24.33649),
    3: (4.87, 13.0, 0.77, 54.68286),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 6.18066e-05, 1.71741e-07, -2.05821e-09),
}  # fmt: skip


def rows(d2, d5, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (18.078, 2.51, 1.48749),  # 1
        (87.432, d2, None),
        (72.989, 1.0, 1.80518),
        (28.479, 3.0, None),
        (0.0, d5, None),  # 5
        (-13.896, 0.8, 1.48749),
        (44.683, 0.3, None),
        (21.066, 2.08, 1.80518),
        (-165.61, 1.99, None),
        (23.57, 1.0, 1.84666),  # 10
        (10.341, 5.41, 1.58313),
        (-21.866, d12, None),
        (-21.457, 2.7, 1.80518),
        (-16.53, 0.15, None),
        (-23.887, 1.3, 1.6968),  # 15
        (-173.494, 3.34, None),
        (-21.396, 1.5, 1.6968),
        (-90.563, d18, None),  # 18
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

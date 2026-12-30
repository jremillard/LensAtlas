"""Zoom lens, 14 elements, 28.84 to 89.41 mm, f/3.8 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d5, d10, d19, d25
    1: (1.53, 5.87, 2.6, 11.67, 4.285763),
    2: (4.05, 3.35, 11.33, 5.58, 20.47072),
    3: (6.28, 1.12, 24.44, 1.12, 42.502966),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.196, 1.09e-05, 8.05e-08, -2.53e-09),
}  # fmt: skip


def rows(d3, d5, d10, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-217.48, 2.0, 1.80518),  # 1
        (-103.0, 1.2, 1.6968),
        (48.69, d3, None),
        (154.19, 1.3, 1.65844),
        (37.47, d5, None),  # 5
        (29.87, 1.0, 1.84666),
        (23.19, 2.9, 1.48749),
        (-101.43, 0.3, None),
        (33.35, 2.3, 1.60311),
        (-173.29, d10, None),  # 10
        (-17.33, 0.87, 1.64769),
        (-64.01, 1.0, None),
        (0.0, 1.0, None),
        (-1012.52, 0.7, 1.48749),
        (39.15, 1.8, 1.84666),  # 15
        (-37.96, 5.17, None),
        (40.91, 1.1, 1.84666),
        (11.63, 5.6, 1.58313),
        (-23.69, d19, None),
        (-29.78, 3.6, 1.84666),  # 20
        (-18.07, 0.2, None),
        (-22.1, 1.3, 1.7432),
        (634.28, 4.38, None),
        (-22.75, 1.5, 1.72916),
        (-113.54, d25, None),  # 25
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

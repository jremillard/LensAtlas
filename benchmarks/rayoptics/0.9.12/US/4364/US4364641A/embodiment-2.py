"""Zoom lens, 12 elements, 21.5 to 34.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d22
    1: (22.517, 38.121454),
    2: (0.513, 51.469316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.986e-05, 1.822e-08, 1.956e-11, 2.16e-13),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (87.25, 2.4, 1.79668),  # 1
        (20.945, 4.35, None),
        (33.125, 2.0, 1.50137),
        (21.95, 4.0, None),
        (67.2, 2.0, 1.79668),  # 5
        (27.96, 6.0, None),
        (37.074, 3.8, 1.72825),
        (677.009, d8, None),
        (64.66, 1.8, 1.67003),
        (-78.003, 3.0, None),  # 10
        (29.692, 4.497, 1.6223),
        (-22.088, 1.0, 1.79668),
        (33.203, 0.1, None),
        (24.71, 3.0, 1.54739),
        (14.01, 6.5, 1.54814),  # 15
        (-46.087, 2.0, None),
        (-34.63, 1.5, 1.80518),
        (27.53, 2.0, None),
        (-179.709, 3.8, 1.50137),
        (-19.92, 0.4, None),  # 20
        (-1000.0, 2.1, 1.51835),
        (-30.653, d22, None),  # 22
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

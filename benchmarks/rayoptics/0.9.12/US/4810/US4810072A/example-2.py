"""Zoom lens, 12 elements, 29 to 48.4 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20, d21, d24
    1: (30.88, 0.05, 2.5, 35.89321),
    2: (9.781, 6.027, 11.521, 35.94434),
}

ASPHERES = {  # surface: K, A4, A6
    20: (0.0, 1.7506e-06, -1.5367e-08),
}  # fmt: skip


def rows(d8, d20, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (94.22, 3.83, 1.60311),  # 1
        (-543.62, 0.12, None),
        (273.38, 1.89, 1.834),
        (20.99, 6.43, None),
        (-312.07, 1.53, 1.7725),  # 5
        (50.62, 2.38, None),
        (36.16, 3.77, 1.84666),
        (248.23, d8, None),
        (27.87, 3.57, 1.6516),
        (1550.26, 1.53, None),  # 10
        (0.0, 0.82, None),
        (27.8, 3.06, 1.60311),
        (44.04, 0.12, None),
        (18.94, 3.06, 1.60311),
        (38.06, 1.36, None),  # 15
        (-321.87, 1.43, 1.84666),
        (26.07, 1.56, 1.834),
        (15.86, 2.45, None),
        (59.27, 2.96, 1.6825),
        (-38.61, d20, None),  # 20
        (0.0, d21, None),
        (-106.97, 1.3, 1.7859),
        (108.72, 4.0, 1.53172),
        (-56.33, d24, None),  # 24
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

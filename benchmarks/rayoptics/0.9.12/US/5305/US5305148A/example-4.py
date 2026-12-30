"""Zoom lens, 4 elements, 36.22 to 67.54 mm, f/5.8 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (9.63, 30.31, 5.161386),
    2: (10.4, 22.28, 20.656079),
    3: (10.73, 16.83, 41.045989),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -5.69e-05, -5.69e-08),
    5: (0.0, 1.54e-05, 1.81e-07),
    6: (0.0, -1.39e-06, -1.75e-07),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (-41.3, 1.2, 1.49171),  # 1
        (73.77, d2, None),
        (24.09, 1.0, 1.58306),
        (13.01, 3.0, 1.49171),
        (-18.63, d5, None),  # 5
        (-17.97, 2.0, 1.49171),
        (163.62, d7, None),  # 7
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

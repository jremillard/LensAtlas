"""Zoom lens, 9 elements, 5.3 to 15.3 mm, f/3.8 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d10, d14, d18, d20
    1: (0.6, 7.418, 3.142, 1.206, 2.415496),
    2: (4.439, 3.578, 2.287, 2.061, 2.468758),
    3: (7.518, 0.5, 1.757, 2.591, 2.488292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.0013314, 0.00012578, -2.9071e-06, 0.0, 0.0),
    8: (0.0, -0.0019343, 0.00011548, -1.866e-06, 0.0, 0.0),
    12: (0.0, -0.00087387, -0.00076491, 0.00044346, -8.3383e-05, 0.0),
    14: (0.0, 0.0029659, -8.6284e-05, 0.00062922, -9.1345e-05, 0.0),
    15: (0.0, -0.0017705, -0.00010599, -1.6088e-05, 2.364e-06, -2.8239e-07),
    16: (0.0, 0.00069986, -6.8554e-05, -1.6895e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (15.662, 0.75, 1.84666),  # 1
        (9.499, 0.176, None),
        (9.726, 2.869, 1.7725),
        (1208.226, d4, None),
        (-173.591, 0.55, 1.7725),  # 5
        (6.399, 1.275, None),
        (-40.319, 0.6, 1.7725),
        (6.348, 0.116, None),
        (7.236, 1.313, 1.84666),
        (70.504, d10, None),  # 10
        (0.0, 0.5, None),
        (2.954, 1.299, 1.7725),
        (6.854, 0.5, 1.84666),
        (3.296, d14, None),
        (5.968, 2.1, 1.51728),  # 15
        (-5.999, 0.138, None),
        (-5.519, 0.6, 1.80518),
        (-8.35, d18, None),
        (0.0, 3.4, 1.5168),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

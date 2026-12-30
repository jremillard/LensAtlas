"""Projection lens for a television tube, 78.26 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.275e-07, -7.562e-10, 3.016e-13, 2.747e-17, -9.126e-20, -6.548e-23),
    2: (0.0, 5.259e-07, -7.944e-11, 2.725e-13, 2.377e-16, -7.377e-20, -4.335e-23),
    3: (-1.0, -4.787e-07, 8.75e-11, 6.063e-14, 2.88e-18, -2.519e-21, 1.101e-24),
    4: (-1.0, -3.346e-07, -1.26e-10, -5.56e-14, 9.904e-18, 1.253e-20, -1.543e-25),
    5: (0.01, 1.236e-06, -4.714e-10, -9.912e-13, 3.271e-16, 5.399e-19, -3.744e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (59.25, 8.0, 1.491),  # 1
    (126.142, 19.841, None),
    (106.127, 29.0, 1.491),
    (-62.052, 40.517, None),
    (-38.078, 5.0, 1.586),  # 5
    (-46.433, 3.0, None),
    (-44.0, 6.0, 1.526),
    (-50.0, 7.0, 1.46),
    (0.0, 6.0, 1.526),
    (0.0, 0.0, None),  # 10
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

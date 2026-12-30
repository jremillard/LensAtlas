"""Projection television lens, 8 lenses, F/1.2, f = 136.04 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1042.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -7.81559e-07, 7.0223e-12, -4.5705e-15, -1.52311e-18),
    12: (0.0, -2.62554e-07, 1.07062e-10, 3.82736e-14, -2.92188e-18),
    13: (-0.271719, 3.24894e-07, -2.84276e-11, 7.41442e-14, -2.9058e-17),
    14: (1.31856, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (222.41, 13.0, 1.69686),  # 1
    (-1164.46, 1.0, None),
    (75.059, 15.3, 1.69686),
    (170.733, 8.0, None),
    (1943.904, 4.5, 1.7049),  # 5
    (66.589, 47.55, None),
    (98.372, 27.0, 1.59161),
    (-142.271, 8.25, None),
    (-145.689, 3.5, 1.62443),
    (-386.033, 35.0, None),  # 10
    (-7268.357, 7.0, 1.49425),
    (-130.565, 21.05, None),
    (-67.941, 3.5, 1.49425),
    (-91.631, 10.0, None),
    (-88.576, 3.0, 1.62443),  # 15
    (0.0, 20.8, 1.41),
    (0.0, 7.0, 1.5423),
    (0.0, 0.0, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))

"""Projection lens for a television tube, 93.8 mm, F/1.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1018.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.876e-07, -5.155e-10, -6.676e-14, 4.619e-17),
    4: (0.0, -4.768e-07, -4.809e-10, -3.521e-14, 6.055e-17),
    10: (0.0, -8.878e-07, -6.168e-10, 1.724e-14, 5.61e-17),
    11: (0.0, -4.481e-07, -1.8e-10, 3.356e-13, 1.39e-16),
    12: (-1.0, 1.212e-06, -2.01e-09, 9.898e-13, -2.475e-16),
    13: (-0.5, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (133.92, 14.7, 1.606),  # 1
    (693.1, 4.69, None),
    (78.63, 10.0, 1.49),
    (84.88, 7.91, None),
    (845.26, 5.0, 1.717),  # 5
    (109.23, 11.87, None),
    (83.66, 4.0, 1.717),
    (59.04, 25.0, 1.697),
    (-146.65, 23.13, None),
    (-421.32, 11.0, 1.49),  # 10
    (-121.03, 34.0, None),
    (-35.59, 4.0, 1.489),
    (-70.0, 4.7, 1.437),
    (0.0, 10.3, 1.54),
    (0.0, 0.0, None),  # 15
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
print(json.dumps(out))

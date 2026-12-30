"""Projection lens for a television tube, 92.2 mm, F/1.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1011.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.309e-07, -2.397e-10, 7.099e-15, 3.673e-18),
    10: (0.0, -1.819e-06, 1.167e-09, -2.795e-12, 1.352e-15),
    11: (0.0, -1.288e-06, 1.605e-09, -2.79e-12, 1.349e-15),
    12: (-1.0, 1.539e-06, -2.721e-09, 1.437e-12, -4.243e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.64, 18.31, 1.589),  # 1
    (197.89, 0.5, None),
    (91.11, 5.0, 1.49),
    (56.97, 14.89, None),
    (1033.96, 5.0, 1.717),  # 5
    (163.63, 9.09, None),
    (77.55, 31.0, 1.697),
    (-60.38, 4.0, 1.717),
    (-127.82, 20.51, None),
    (-157.39, 6.0, 1.49),  # 10
    (-98.17, 32.0, None),
    (-35.8, 4.0, 1.489),
    (-55.0, 4.7, 1.437),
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

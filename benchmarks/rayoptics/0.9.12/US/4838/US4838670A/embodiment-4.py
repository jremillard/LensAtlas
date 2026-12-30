"""Projection television lens, 5 lenses, F/1, f = 90 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 837.14  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.59238, -9.60725e-07, -2.65743e-10, -9.05243e-14, 0.0),
    2: (0.0, -2.68472e-07, -3.6209e-11, -6.50652e-14, 0.0),
    3: (0.0, 7.97598e-08, 4.69099e-11, -1.19729e-14, 0.0),
    8: (0.0, -2.08932e-08, -2.75202e-10, 9.38775e-14, 0.0),
    9: (-3.33883, -5.94195e-06, 1.5504e-09, -4.7509e-13, -4.34793e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (99.972, 16.0, 1.49425),  # 1
    (-209.349, 17.88, None),
    (-150.759, 3.5, 1.592),
    (83.604, 4.23, None),
    (92.831, 30.0, 1.62307),  # 5
    (-109.967, 1.0, None),
    (147.04, 15.0, 1.49425),
    (-191.743, 45.48, None),
    (-43.585, 3.5, 1.49425),
    (0.0, 13.0, 1.4119),  # 10
    (0.0, 11.5, 1.5423),
    (0.0, 0.0, None),  # 12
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

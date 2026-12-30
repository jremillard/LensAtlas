"""Projection lens for a television tube, 133.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2827.53  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.5954e-08, -7.4753e-12, 1.8701e-15, 3.2032e-21),
    3: (0.0, -3.6755e-07, -5.6833e-12, -2.2046e-14, 2.4472e-18),
    7: (0.0, 4.8342e-08, -6.8339e-12, -6.2994e-15, 1.623e-18),
    11: (0.0, 6.8692e-08, 3.2993e-11, -1.1425e-14, 3.3152e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (115.569, 25.0, 1.49037),  # 1
    (329.71, 2.69, None),
    (94.738, 6.0, 1.49037),
    (91.89, 21.61, None),
    (1476.01, 4.0, 1.58557),  # 5
    (78.085, 26.55, 1.49037),
    (322.36, 1.0, None),
    (113.538, 33.87, 1.58913),
    (-160.161, 31.18, None),
    (-442.04, 10.0, 1.48928),  # 10
    (-131.533, 31.5, None),
    (-65.636, 5.0, 1.62004),
    (-150.0, 15.0, 1.4366),
    (0.0, 14.1, 1.55206),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))

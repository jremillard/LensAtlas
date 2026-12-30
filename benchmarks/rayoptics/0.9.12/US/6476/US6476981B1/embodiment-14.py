"""Projection television lens with plastic aspheres, 11.74 mm F/3, embodiment 14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 658.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-26.16893, 4.227432e-05, -9.466499e-08, 1.842539e-10, -1.319885e-13, -4.221653e-17, 1.419174e-19),
    2: (-1.930807, 3.871608e-05, -1.018586e-07, 2.019807e-10, -1.701488e-13, 2.01313e-17, 1.637545e-20),
    17: (-68.23142, 2.28362e-05, -2.70887e-07, -6.283583e-10, 2.837882e-12, -1.158778e-14, 4.216551e-17),
    18: (-99.99808, 4.451478e-05, -1.447993e-07, -9.556536e-10, 3.473324e-12, -4.533846e-15, 1.169178e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-603.1793, 2.955373, 1.489992),  # 1
    (-1252.088, 1.387986, None),
    (60.69826, 1.726508, 1.788),
    (18.98092, 15.47505, None),
    (227.6034, 1.510625, 1.539875),  # 5
    (49.67085, 0.9771814, None),
    (63.10602, 5.374711, 1.757),
    (38.44805, 15.32823, None),
    (42.82509, 13.00048, 1.76182),
    (-114.9597, 10.55714, None),  # 10
    (0.0, 12.39753, None),
    (-21.24778, 1.500236, 1.80518),
    (22.53205, 4.233733, 1.799349),
    (-48.86455, 0.2497661, None),
    (32.98936, 10.18058, 1.75487),  # 15
    (-33.90229, 0.2819121, None),
    (79.17403, 1.495547, 1.489992),
    (225.3868, 5.0, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 20
    (0.0, 2.74, 1.471693),
    (0.0, 1.625134, None),  # 22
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

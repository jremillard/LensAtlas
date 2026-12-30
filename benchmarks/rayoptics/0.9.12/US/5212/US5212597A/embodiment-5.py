"""Projection lens for a television tube, 141.1 mm, F/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3347.4  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.315002e-07, -8.3303212e-12, -6.2695348e-16, -1.7725284e-19),
    2: (0.0, 2.1684066e-08, 4.0831475e-12, -7.1172807e-16, -1.0935648e-19),
    3: (0.0, 6.3715896e-07, -7.7727237e-11, 6.3176244e-15, -1.9108412e-19),
    4: (0.0, 4.6533706e-07, -7.5139162e-11, 6.7069834e-15, -2.425135e-19),
    12: (0.0, -7.8200334e-07, 3.1862923e-11, -8.6099283e-16, -1.1342997e-21),
    13: (0.0, -4.3268398e-07, -1.2927298e-11, 3.5458889e-14, -1.1489533e-17),
    14: (0.0, 1.901696e-07, -1.6952749e-10, 9.3618812e-14, -1.9716303e-17),
    15: (0.0, -1.2723903e-07, -3.7573942e-11, 4.6667094e-15, 3.8043569e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (233.78, 12.0, 1.49217),  # 1
    (0.0, 33.49, None),
    (-112.78, 10.0, 1.49217),
    (-105.35, 17.15, None),
    (-147.65, 4.5, 1.59155),  # 5
    (139.78, 1.36, None),
    (138.64, 26.95, 1.7389),
    (-295.78, 6.66, None),
    (102.65, 38.8, 1.60586),
    (-162.52, 4.75, 1.8516),  # 10
    (-405.54, 32.51, None),
    (-403.43, 9.0, 1.49217),
    (-282.91, 37.24, None),
    (-60.3, 4.9, 1.49217),
    (-1941.46, 5.4, None),  # 15
    (0.0, 6.5, 1.54212),
    (0.0, 4.81, 1.43),
    (0.0, 5.75, 1.57125),
    (0.0, 0.0, None),  # 19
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

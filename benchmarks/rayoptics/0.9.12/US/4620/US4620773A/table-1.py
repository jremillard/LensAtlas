"""Projection television lens, 117.4 mm F/0.95, first version. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1114.96  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.4255, -3.5287e-08, -2.3657e-11, 4.2062e-15, -4.0562e-19),
    3: (0.0, 1.604e-08, 2.0191e-11, -1.3966e-14, 9.6989e-19),
    6: (0.0, 8.668e-07, -7.1927e-10, 4.6958e-13, -1.1984e-16),
    7: (0.4783, -1.766e-07, -5.0111e-10, -3.1723e-13, -1.104e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (276.74, 10.0, 1.4934),  # 1
    (0.0, 115.0, None),
    (94.126, 32.0, 1.4934),
    (-230.0, 1.1, None),
    (80.8, 20.0, 1.4934),  # 5
    (100.0, 52.0, None),
    (-64.0, 5.0, 1.4934),
    (0.0, 14.9495, None),  # 8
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

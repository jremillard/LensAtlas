"""Wide-angle projection lens with a long back distance, 108.24 mm, F/3.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 1241.61  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.1495e-06, 8.0396e-11, 1.5864e-13, 6.6273e-17, -9.4058e-20, 5.0338e-23),
    10: (0.0, -8.0611e-07, -2.2254e-09, -1.2837e-12, 3.539e-15, 7.9124e-18, -3.2865e-20),
    16: (0.0, 5.8121e-07, 2.1925e-10, -2.1401e-15, -3.6387e-17, 3.7385e-20, -1.0942e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (72.6598, 5.0, 1.49378),  # 1
    (32.9936, 20.2616, None),
    (431.1641, 15.0, 1.62408),
    (-64.833, 3.0, 1.74435),
    (886.8083, 15.701, None),  # 5
    (333.5692, 3.0, 1.8393),
    (26.6827, 14.0, 1.67765),
    (-156.6556, 1.1643, None),
    (-115.3066, 4.0, 1.49354),
    (-126.3225, 1.87, None),  # 10
    (0.0, 25.0638, None),
    (-629.796, 12.0, 1.51872),
    (-61.1854, 4.0, 1.74706),
    (0.0, 3.7387, None),
    (-191.831, 10.0, 1.49378),  # 15
    (-68.286, 0.2, None),
    (-188.4562, 20.0, 1.51872),
    (-54.0627, 250.0632, None),  # 18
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

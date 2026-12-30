"""Rear projection lens with a prism that folds the light, 13.36 mm F/2.5, example 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.67  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 1.3402e-05, -1.86749e-08, 1.3549e-11, -5.56518e-15, 0.0),
    6: (-0.68337622, 7.42671e-06, -2.12232e-08, -7.90765e-12, 2.31146e-14, -1.17501e-17),
    20: (0.0, 4.15417e-06, 2.3579e-08, -3.96264e-11, 5.78079e-14, 0.0),
    21: (0.0, 1.89816e-05, 3.64673e-08, 3.84976e-11, -7.01516e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (65.07726, 5.0, 1.7545),  # 1
    (40.82868, 11.0719, None),
    (67.43961, 5.0, 1.7545),
    (31.99144, 11.3907, None),
    (149.13687, 5.0, 1.493),  # 5
    (29.0862, 11.0, None),
    (0.0, 60.0, 1.5168),
    (0.0, 6.0, None),
    (-353.78193, 8.8647, 1.85),
    (51.36534, 1.9992, None),  # 10
    (119.32491, 4.6297, 1.54072),
    (-76.29051, 0.1, None),
    (36.70448, 9.9331, 1.80518),
    (-1019.09789, 17.9592, None),
    (0.0, 1.6196, None),  # 15
    (-33.93368, 3.0, 1.80518),
    (30.40619, 0.03, 1.514),
    (30.40619, 3.0, 1.5168),
    (165.81411, 0.1, None),
    (45.09654, 10.0, 1.493),  # 20
    (-43.44632, 3.5965, None),
    (-14442.51878, 9.0, 1.4931),
    (-25.91728, 46.0, None),
    (57.58558, 5.0, 1.62041),
    (0.0, 5.814731, None),  # 25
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

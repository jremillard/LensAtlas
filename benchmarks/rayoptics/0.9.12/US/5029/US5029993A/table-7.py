"""Projection lens for a television tube, wide angle, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 701.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.8137, -1.5886e-06, -3.346e-09, 2.5926e-12, -5.6081e-16),
    2: (2.3921, -1.5798e-06, -2.5927e-09, 2.6404e-12, -5.8014e-16),
    5: (-68.5873, 6.9339e-07, -5.6883e-10, -1.6146e-13, -5.1634e-17),
    6: (-143.9, -8.311e-07, 1.6224e-09, -1.2352e-12, 1.9594e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (93.39, 7.049, 1.4936),  # 1
    (133.892, 18.843, None),
    (77.574, 17.3, 1.59096),
    (-106.273, 24.974, None),
    (249.038, 8.012, 1.4936),  # 5
    (-208.647, 22.6, None),
    (-38.823, 3.0, 1.51827),
    (-100.0, 2.0, 1.41),
    (0.0, 13.8, 1.5401),  # 9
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["focus"] = None  # this program cannot calculate it
print(json.dumps(out))

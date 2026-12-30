"""Projection lens, 8 elements, 175.58 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, -6.745e-08, 8.949e-12, -7.054e-15, 6.228e-19),
    6: (-0.1473, 2.391e-09, 1.816e-11, -8.81e-15, 1.054e-18),
    12: (-10.9, -9.882e-09, -1.06e-12, -8.317e-15, 7.785e-20),
    13: (47.68, 1.002e-07, -2.191e-11, -4.955e-16, 3.893e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (127.725, 25.0, 1.62286),  # 1
    (210.209, 4.3, None),
    (164.885, 5.0, 1.73432),
    (109.11, 9.2, None),
    (128.0, 30.7, 1.49354),  # 5
    (138.61, 43.4, None),
    (140.352, 44.0, 1.62286),
    (-118.003, 7.0, 1.81265),
    (-182.421, 6.0, None),
    (130.036, 10.0, 1.73432),  # 10
    (109.807, 22.5, None),
    (562.17, 22.0, 1.49354),
    (-642.0, 39.0, None),
    (-80.551, 7.0, 1.62409),
    (0.0, 21.0, 1.4349),  # 15
    (0.0, 7.0, 1.53604),
    (0.0, 0.001994362, None),  # 17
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

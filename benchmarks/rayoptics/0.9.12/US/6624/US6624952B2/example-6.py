"""Rear projection lens with a prism that folds the light, 13.08 mm F/2.5, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.65  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-8.12318, 4.68114e-06, -1.53772e-09, 3.01414e-13, 5.18964e-17, -3.40095e-20),
    2: (-4.48402, 6.18262e-06, 1.18789e-10, -1.6198e-12, -6.3352e-16, 4.5496e-19),
    12: (-0.60375, 2.34424e-06, 9.33724e-08, 9.47898e-11, -1.23149e-12, 3.8781e-15),
    13: (-0.78885, 1.99132e-05, 6.4904e-08, 2.62754e-10, -5.9866e-13, 1.19404e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (226.43953, 4.5934, 1.522),  # 1
    (47.14913, 8.987, None),
    (77.49715, 3.0, 1.7435),
    (34.93511, 15.2138, None),
    (-576.25105, 2.4645, 1.5725),  # 5
    (32.18798, 13.6355, None),
    (0.0, 47.3021, 1.5168),
    (0.0, 1.9875, None),
    (53.67744, 7.0676, 1.74),
    (-300.00813, 20.5582, None),  # 10
    (0.0, 2.8726, None),
    (-22.8673, 7.7983, 1.522),
    (-25.80086, 4.30704, None),
    (87.78013, 10.0695, 1.4931),
    (-24.56867, 0.2, None),  # 15
    (-64.35401, 3.0, 1.7569),
    (29.33747, 0.0301, 1.514),
    (29.33747, 6.9538, 1.48749),
    (539.91599, 3.5, None),
    (391.75435, 5.1013, 1.62337),  # 20
    (-47.92392, 5.0, None),
    (0.0, 1.3, 1.5168),
    (0.0, 28.7, None),
    (59.15935, 4.68, 1.60944),
    (0.0, 4.33, None),  # 25
    (0.0, 1.2, 1.5168),
    (0.0, -0.1045439, None),  # 27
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

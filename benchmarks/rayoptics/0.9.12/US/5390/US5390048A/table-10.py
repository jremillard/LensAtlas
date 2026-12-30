"""Projection lens, 10 elements, 60.345 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-39.8925, -9.86547e-07, 3.07179e-10, -2.07551e-13, 1.21892e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (91.348, 3.0, 1.51825),  # 1
    (50.197, 15.0, None),
    (155.383, 10.0, 1.65222),
    (-216.061, 0.85, None),
    (97.077, 3.0, 1.68081),  # 5
    (31.614, 20.0, None),
    (-1431.057, 9.78, 1.65222),
    (-44.882, 2.0, 1.68081),
    (397.165, 79.77, None),
    (-364.035, 2.0, 1.81265),  # 10
    (145.998, 7.6, 1.51825),
    (-97.325, 1.7, None),
    (-426.566, 5.4, 1.51825),
    (-92.399, 0.2, None),
    (422.296, 8.0, 1.51825),  # 15
    (-120.257, 165.0, None),
    (0.0, 7.0, 1.49383),
    (-89.525, 8.443928, None),  # 18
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

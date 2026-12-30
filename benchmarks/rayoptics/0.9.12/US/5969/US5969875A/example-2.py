"""Projection lens, 9 elements, 25.68 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.07184, -4.873e-08, 2.024e-09, -4.224e-12, 1.956e-15, 6.161e-19, -2.087e-21),
    17: (-2.304, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (93.07, 13.45, 1.51633),  # 1
    (-276.19, 0.2, None),
    (40.68, 2.5, 1.51633),
    (24.91, 15.54, None),
    (-44.69, 2.0, 1.60311),  # 5
    (39.17, 24.07, None),
    (2312.97, 2.0, 1.72),
    (42.57, 6.41, None),
    (58.23, 7.21, 1.84666),
    (-1483.94, 33.2, None),  # 10
    (-563.75, 2.2, 1.84666),
    (51.81, 15.57, 1.60311),
    (-52.61, 0.2, None),
    (67.19, 8.05, 1.60311),
    (-260.05, 25.0, None),  # 15
    (0.0, 59.0, None),
    (30.46, 6.5, 1.51633),
    (0.0, 5.842377, None),  # 18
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

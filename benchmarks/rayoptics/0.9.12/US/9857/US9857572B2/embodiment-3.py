"""Projection lens, 6 elements, 16.458 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.33e-06, -4.04e-08, 1.93e-10, -4.81e-13, 5.11e-16),
    2: (-0.36042, -1.4e-05, -1.58e-07, 3.71e-10, -1.55e-12, -1.84e-15),
    11: (0.0, -3.36e-05, -4.45e-08, -3.34e-10, 1.5e-12, -5.55e-15),
    12: (0.352917, -7.26e-06, -3.02e-08, -1.96e-10, 7.23e-13, -2.34e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (129.0124, 3.705238, 1.52516),  # 1
    (13.20766, 27.59851, None),
    (35.02584, 4.400845, 1.834),
    (-166.657, 11.62094, None),
    (0.0, 9.265208, None),  # 5
    (-20.794, 4.128043, 1.784723),
    (24.2859, 6.783116, 1.622992),
    (-58.0064, 0.143169, None),
    (52.40851, 5.711219, 1.772499),
    (-41.6739, 0.377883, None),  # 10
    (-1196.02, 6.212418, 1.52512),
    (-29.278, 10.58329, None),
    (0.0, 24.72, 1.5168),
    (0.0, 0.1, None),
    (0.0, 0.0, None),  # 15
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

"""Projection lens, 6 elements, 11.4 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.57  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (5.0557, 0.00058438, -1.2589e-05, 1.9912e-07, -2.6761e-09, 2.7457e-12),
    2: (2.7905, 0.0001329, -3.9084e-05, 5.8789e-07, 9.3087e-09, 9.8224e-12),
    3: (-1.125, -0.00010966, -2.4639e-05, 4.6756e-07, 0.0, 0.0),
    4: (-1.4889, -0.00030286, -2.6314e-05, -9.1856e-07, 0.0, 0.0),
    9: (-35.578, 4.9961e-06, 6.7542e-07, -7.3136e-09, -7.0093e-11, 2.3571e-13),
    10: (0.047415, 0.00016022, 1.1273e-06, 1.654e-08, -9.7209e-12, -9.1563e-14),
    11: (1.2657, 9.4695e-05, -3.4377e-07, 1.5525e-09, 1.0998e-12, 0.0),
    12: (-71.897, 6.0104e-05, -2.4976e-07, 2.1497e-10, 3.2602e-12, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.774, 3.189, 1.53116),  # 1
    (11.66, 0.107, None),
    (6.079, 2.2, 1.84666),
    (7.218, 1.818, None),
    (0.0, 2.406, None),  # 5
    (-3.886, 1.008, 1.84666),
    (0.0, 3.317, 1.816),
    (-7.922, 0.122, None),
    (29.079, 4.206, 1.53116),
    (-9.322, 0.1, None),  # 10
    (18.375, 3.038, 1.53116),
    (-64.246, 0.4, None),
    (0.0, 13.0, 1.7433),
    (0.0, 0.5, None),
    (0.0, 1.1, 1.5),  # 15
    (0.0, 0.3, None),  # 16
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

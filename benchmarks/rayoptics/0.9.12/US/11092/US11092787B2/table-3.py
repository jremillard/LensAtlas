"""Miniature camera lens, 7 elements, 1.24 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.12985, -0.0487138, 0.00113319, 0.000452245, -2.85419e-05),
    4: (-0.923734, -0.0460091, -0.015126, 0.0025106, 0.00037655),
    7: (-1.331911, -0.0362233, -0.11711, 0.253705, -0.598218),
    8: (0.702326, 0.0278226, 0.0357437, -0.178962, 0.131552),
    9: (-2.819068, 0.0661356, -0.0197971, -0.318434, 0.283804),
    10: (99.0, 0.0693533, 0.0422977, -0.0651776, 0.0277398),
    11: (-5.98309, 0.0102144, -0.0018351, -0.00282294, -0.00199358),
    12: (-8.16223, 0.00587977, -0.00344574, -0.00221578, -0.00123698),
    13: (-6.295668, -0.0755875, -0.00365516, 0.000537093, 0.000246945),
    14: (-3.5498, -0.0725461, 0.00750126, -0.00287088, 0.000545493),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.998, 0.7, 1.72916),  # 1
    (2.7, 1.056, None),
    (1.73954, 0.4, 1.5441),
    (0.86475, 1.694, None),
    (3.254, 1.15, 1.834805),  # 5
    (-11.688, 0.707, None),
    (2.56014, 0.924, 1.5441),
    (-1.31817, 0.061, None),
    (-1.16987, 0.4, 1.651),
    (-178.69605, 0.042, None),  # 10
    (1.68516, 0.571, 1.5441),
    (2.69636, 0.158, None),
    (1.58078, 0.564, 1.5441),
    (2.113, 0.5, None),
    (0.0, 0.11, 1.516798),  # 15
    (0.0, 0.346961, None),  # 16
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

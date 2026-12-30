"""Projection television lens, 8 lenses, F/1.2, f = 136.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1042.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -8.06844e-07, -3.87241e-13, -3.18224e-15, -1.51116e-18),
    12: (0.0, -2.96426e-07, 1.03691e-10, 3.70839e-14, -2.93265e-18),
    13: (-0.397428, 3.29946e-07, -4.53491e-11, 7.43436e-14, -2.90521e-17),
    14: (1.12002, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (192.317, 14.0, 1.71641),  # 1
    (-1893.531, 1.0, None),
    (82.736, 15.0, 1.69686),
    (174.442, 8.5, None),
    (2117.169, 4.5, 1.7049),  # 5
    (74.059, 56.0, None),
    (96.682, 23.0, 1.59161),
    (-136.337, 1.2, None),
    (-134.911, 3.5, 1.62443),
    (-284.008, 42.26, None),  # 10
    (3693.241, 7.0, 1.49425),
    (-186.46, 20.49, None),
    (-78.2, 7.0, 1.49425),
    (-85.41, 5.0, None),
    (-71.409, 3.0, 1.62443),  # 15
    (0.0, 20.8, 1.41),
    (0.0, 7.0, 1.5423),
    (0.0, 0.0, None),  # 18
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))

"""Miniature camera lens, 6 elements, 7.5 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-5.86699, -0.000896118, 1.23087e-06),
    2: (-1.11462, 0.00518382, 0.000747793),
    3: (2.23083, 0.00229189, 9.11689e-05),
    4: (39.8608, -0.00107969, -0.000103444),
    5: (-26.6134, 0.000291291, -0.000580559),
    6: (32.5993, 0.00105064, -0.00038985),
    8: (-3.31035, 0.000936039, 4.4806e-05),
    9: (1.6217, -0.000130807, 0.000197962),
    10: (-18.4308, -0.00971624, 0.000568105),
    11: (-28.878, -0.010157, 0.000138466),
    12: (-90.0, -0.014773, -1.20913e-05),
    13: (-54.2659, -0.00867083, 0.000390008),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.194, 1.3, 1.62041),  # 1
    (2.2, 2.67, None),
    (6.346, 1.4, 1.5924),
    (-26.449, 0.5, None),
    (-41.518, 0.8, 1.80518),  # 5
    (14.348, 0.1, None),
    (0.0, 0.1, None),
    (4.979, 1.2, 1.64),
    (-7.878, 3.48, None),
    (-7.653, 1.8, 1.5924),  # 10
    (-7.611, 0.5, None),
    (-12.407, 1.0, 1.84666),
    (52.342, 3.06453, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

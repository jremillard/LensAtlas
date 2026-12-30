"""Miniature camera lens, 4 elements, 5.65 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (3.60586, -0.023942, -0.00908604, 0.00494773, -0.00242591, 0.0),
    3: (0.796499, 0.00344276, 0.00491423, -0.000735909, -0.000391625, 0.0),
    4: (-1.16292, -0.0266997, 0.0133778, -0.00216304, 1.1788e-05, 0.0),
    5: (-2.74175, -0.00869543, 0.00761202, 0.000365857, -0.000416583, 0.0),
    6: (13.4604, 0.0174964, -0.0036024, 0.00258496, -0.000216375, 0.0),
    7: (-3.30935, -0.023416, 0.00524974, -0.000393672, 1.5204e-05, 8.511e-06),
    8: (6.21112, -0.0481274, 0.00812398, -0.000936988, 5.2209e-05, -2.099e-06),
    9: (-5.04126, -0.0265176, 0.00430754, -0.000563264, 3.8443e-05, -1.161e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.13, None),  # 1
    (31.348, 1.11, 1.497),
    (-2.513, 0.12, None),
    (2.821, 0.52, 1.92286),
    (1.887, 0.76, None),  # 5
    (-7.997, 2.18, 1.492),
    (-1.463, 0.1, None),
    (8.202, 1.01, 1.571),
    (1.431, 1.0, None),
    (0.0, 0.1, 1.5163),  # 10
    (0.0, 1.04, None),  # 11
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

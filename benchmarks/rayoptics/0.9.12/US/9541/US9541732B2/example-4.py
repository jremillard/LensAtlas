"""Miniature camera lens, 6 elements, 2.58 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.56111597, 0.026379569, 0.06097983, -0.15410195, 0.27225848, -0.340305, 0.0, 0.0),
    2: (-43307.249, 0.055496179, -0.088806192, 0.18679677, -0.36880101, 0.23517579, 0.0, 0.0),
    4: (3569.2809, 0.10702759, 0.092658044, -0.17866221, 0.047580326, 0.4249119, 0.0, 0.0),
    5: (-0.76850564, 0.11073321, 0.27080351, 0.19368353, -1.856254, 4.8748126, 0.0, 0.0),
    6: (110.25335, -0.12975498, -0.2206794, 0.4168115, -0.67656556, -0.53836411, 0.0, 0.0),
    7: (187.99436, -0.22969899, -0.21742967, 0.10003602, -0.66756683, -0.10556445, 0.0, 0.0),
    8: (4783.3143, -0.4285641, -0.34818677, 0.26518763, 0.074954774, -1.2932578, 0.0, 0.0),
    9: (-2535.8872, -0.38588068, -0.14544375, 0.082583863, 0.11991825, -0.27344438, 0.0, 0.0),
    10: (-217590.65, -0.13079882, -0.26089557, 1.6180474, -5.4320361, 9.0637358, -7.6905609, 2.0333774),
    11: (-5.2643704, -0.16277204, 0.020559726, 0.59633918, -0.60047519, -0.16672172, 0.36324345, -0.10480118),
    12: (-2.6686129, -0.56765843, 0.75064032, -0.7085244, 0.25097469, 0.054455113, 0.07724108, -0.08050361),
    13: (-13.702007, -0.29319915, 0.36435032, -0.31687894, 0.16974499, -0.06235293, 0.014844654, -0.0016331469),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1818, 0.348, 1.544),  # 1
    (98.0343, 0.0602, None),
    (0.0, 0.0608, None),
    (50.511, 0.1747, 1.65),
    (2.3991, 0.1435, None),  # 5
    (6.9719, 0.4517, 1.544),
    (-10.5191, 0.0673, None),
    (55.2724, 0.1706, 1.65),
    (-87.9191, 0.2149, None),
    (98.3353, 0.4888, 1.544),  # 10
    (-0.9324, 0.1879, None),
    (-1.4418, 0.229, 1.544),
    (1.2381, 0.25, None),
    (0.0, 0.25, 1.517),
    (0.0, 0.1764, None),  # 15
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))

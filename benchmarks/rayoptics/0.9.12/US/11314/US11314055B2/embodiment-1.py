"""Miniature camera lens, 6 elements, 3.433 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.87381, -0.0031116, -0.0004149, 0.037159, -0.049957, 0.033032, 0.0, 0.0),
    2: (-22.483, -0.1967, 0.4638, -0.59181, 0.45686, -0.15109, 0.0, 0.0),
    3: (1.1429, -0.32016, 0.35717, -0.27901, -0.020101, 0.20465, -0.1252, 0.0),
    4: (-0.32305, -0.10038, 0.017628, 0.15567, -0.31104, 0.25778, -0.092324, 0.0),
    5: (67.503, -0.040646, -0.032498, -0.0422, 0.059622, -0.067143, 0.0, 0.0),
    6: (-32.383, -0.12777, 0.069532, -0.061152, -0.20026, 0.35569, -0.24624, 0.066348),
    7: (7.4332, -0.3848, 0.29294, -0.24103, -0.019698, 0.14029, -0.049209, 0.0),
    8: (-11.399, -0.24244, 0.2671, -0.26359, 0.16953, -0.067845, 0.017158, -0.0021593),
    9: (-73.645, -0.089673, 0.072231, -0.027339, -0.0044408, 0.0071622, -0.0015479, 0.0),
    10: (-3.5524, -0.13449, 0.11863, -0.10063, 0.058941, -0.015897, 0.0016455, -2.5283e-05),
    11: (-63.892, -0.17073, 0.083685, -0.028024, 0.0067742, -0.0010237, 8.439e-05, -2.8991e-06),
    12: (-4.8623, -0.07556, 0.032469, -0.0096099, 0.0018289, -0.00022231, 1.5493e-05, -4.609e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.935, 0.41, 1.5445),  # 1
    (3.641, 0.066, None),
    (2.07, 0.317, 1.6614),
    (1.932, 0.332, None),
    (10.166, 0.466, 1.5445),  # 5
    (23.334, 0.147, None),
    (4.014, 0.264, 1.6355),
    (2.242, 0.083, None),
    (12.816, 1.032, 1.5445),
    (-1.296, 0.5, None),  # 10
    (3.086, 0.449, 1.5352),
    (0.973, 0.555, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.168, None),  # 14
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

"""Miniature camera lens, 6 elements, 3.55 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.35301, 0.0016027, 0.035779, -0.094453, 0.13773, -0.07452, 0.0, 0.0),
    2: (-1.0, -0.2098, 0.48042, -0.62558, 0.41284, -0.12953, 0.0, 0.0),
    4: (-14.387, -0.20227, 0.24971, -0.16181, -0.076341, 0.014483, 0.0, 0.0),
    5: (-6.4675, -0.13637, 0.1364, 0.040601, -0.23242, 0.089732, 0.021297, 0.0),
    6: (0.0, -0.078051, -0.052011, 0.086959, -0.090267, 0.090669, -0.021326, 0.0),
    7: (-30.0, -0.24535, 0.01968, 0.0029556, 0.064648, -0.053463, 0.01892, 0.0),
    8: (-6.2794, -0.088481, -0.3316, 0.7761, -0.63596, 0.26963, -0.05103, 0.0),
    9: (-0.72521, -0.035841, -0.049259, 0.24192, -0.21776, 0.09258, -0.014422, 0.0),
    10: (-10.569, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (2.7775, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-12.522, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-4.2272, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.145, 0.501, 1.544),  # 1
    (9.144, 0.031, None),
    (0.0, 0.092, None),
    (1.835, 0.22, 1.65),
    (1.488, 0.308, None),  # 5
    (-48.254, 0.629, 1.544),
    (-2.442, 0.219, None),
    (-1.0, 0.25, 1.65),
    (-1.678, 0.053, None),
    (1.383, 0.28, 1.544),  # 10
    (3.807, 0.597, None),
    (1.723, 0.32, 1.544),
    (1.022, 0.492, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.408, None),  # 15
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

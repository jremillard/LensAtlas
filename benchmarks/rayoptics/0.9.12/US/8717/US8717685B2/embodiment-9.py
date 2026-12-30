"""Miniature camera lens, 6 elements, 3.52 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.5288, -0.0037526, 0.021471, -0.06653, 0.076731, -0.040661, 0.0, 0.0),
    2: (-1.0, -0.088895, 0.29912, -0.50034, 0.40878, -0.14705, 0.0, 0.0),
    4: (-22.954, -0.028275, 0.09125, -0.085593, -0.029297, 0.026074, 0.0, 0.0),
    5: (-7.5509, 0.0014519, 0.015629, -0.00018326, -0.057192, 0.018944, 0.01888, 0.0),
    6: (-25.08, -0.070653, 0.013802, -0.022664, -0.073361, 0.061224, 0.0070387, 0.0),
    7: (-1.6431, -0.10256, -0.051573, 0.016578, 0.074904, -0.072255, 0.015974, 0.0),
    8: (-4.9197, -0.10133, -0.24251, 0.75486, -0.65803, 0.26606, -0.0458, 0.0),
    9: (-0.55515, -0.053676, -0.020419, 0.26444, -0.22948, 0.089426, -0.013568, 0.0),
    10: (-7.767, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (0.46589, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-17.757, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-4.1047, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.657, 0.434, 1.592),  # 1
    (-19.57, 0.015, None),
    (0.0, 0.081, None),
    (2.155, 0.24, 1.64),
    (1.438, 0.351, None),  # 5
    (11.949, 0.668, 1.566),
    (-3.817, 0.195, None),
    (-1.024, 0.25, 1.64),
    (-1.655, 0.05, None),
    (1.346, 0.28, 1.535),  # 10
    (3.361, 0.693, None),
    (2.375, 0.394, 1.535),
    (1.289, 0.492, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.258, None),  # 15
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

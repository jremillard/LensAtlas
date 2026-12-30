"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.059  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.015434, -0.002116, 0.00015, -4e-06),
    4: (0.0, 0.012125, 0.003874, 0.002595, -0.000985),
    5: (0.0, 0.010111, 0.008928, -0.001295, 0.000102),
    6: (0.0, 0.027193, 0.005965, 0.0, 0.0),
    8: (0.0, 0.001671, -0.03033, 0.027011, -0.034769),
    9: (0.0, 0.084583, -0.077767, 0.041918, -0.011029),
    10: (0.0, 0.06687, -0.074507, 0.030336, -0.006024),
    11: (0.0, 0.031499, -0.011608, 0.003965, -0.00062),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.698, 0.75, 1.7725),  # 1
    (3.293, 2.243, None),
    (-6.743, 0.778, 1.5348),
    (1.887, 1.078, None),
    (4.235, 1.726, 1.6612),  # 5
    (-21.574, 0.847, None),
    (0.0, 0.0, None),
    (6.955, 1.417, 1.5348),
    (-1.497, 0.1, None),
    (-2.466, 0.5, 1.6612),  # 10
    (8.001, 0.1, None),
    (5.972, 1.653, 1.7725),
    (-3.506, 0.1, None),
    (0.0, 0.4, 1.5168),
    (0.0, 2.312, None),  # 15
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))

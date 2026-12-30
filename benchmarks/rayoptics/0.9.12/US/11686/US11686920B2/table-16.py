"""Miniature camera lens, 6 elements, 3.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.1e-05, -3.2e-05, 0.0),
    2: (-0.070237, -0.001152, -0.00015, 0.0),
    3: (-1.91777, 0.001147, -0.000301, 0.000675),
    4: (0.92986, 0.004549, -0.00026, 0.000653),
    8: (-54.81723, 0.002066, 0.000217, -2e-05),
    9: (22.549235, -0.027599, 0.002957, -0.000119),
    10: (6.951181, -0.01325, 0.000595, 0.0),
    11: (-25.81716, -0.001702, 0.001055, -4.5e-05),
    12: (-8.669333, -0.007171, 0.001496, -6.6e-05),
    13: (-52.60729, -0.003063, 0.000116, 2e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-89.277, 0.553, 1.5348),  # 1
    (1.889, 1.586, None),
    (7.517, 0.6, 1.6612),
    (17.903, 0.43, None),
    (0.0, 0.129, None),  # 5
    (-50.109, 2.013, 1.755),
    (-3.995, 0.336, None),
    (10.285, 1.382, 1.5348),
    (-17.065, 0.105, None),
    (-12.604, 0.496, 1.6612),  # 10
    (4.469, 0.2, None),
    (2.968, 1.519, 1.5348),
    (-9.847, 0.5, None),
    (0.0, 0.4, 1.5168),
    (0.0, 3.2, None),  # 15
    (0.0, 0.4, 1.5168),
    (0.0, 0.17, None),  # 17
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

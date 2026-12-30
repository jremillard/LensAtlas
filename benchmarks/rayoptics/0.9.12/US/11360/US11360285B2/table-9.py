"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.06  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.007072, -0.000479, 1e-05, 0.0),
    4: (0.0, 0.028431, 0.003074, 0.001761, -0.001496),
    5: (0.0, 0.041547, 0.001255, 0.00032, -0.000336),
    6: (0.0, 0.090281, 0.014834, 0.0, 0.0),
    8: (0.0, 0.050162, 0.008309, -0.007891, 0.0),
    9: (0.0, 0.024197, 0.015536, -0.00749, 0.004248),
    12: (0.0, 0.033415, -0.006158, -0.002173, 0.000603),
    13: (0.0, 0.036963, -0.005087, -0.001664, 0.000279),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.4, 0.758, 1.7725),  # 1
    (3.123, 2.154, None),
    (-8.038, 0.84, 1.5348),
    (2.105, 0.295, None),
    (2.924, 2.2, 1.6612),  # 5
    (3.972, 0.841, None),
    (0.0, 0.102, None),
    (5.05, 1.5, 1.5348),
    (-4.111, 0.1, None),
    (5.503, 1.486, 1.7725),  # 10
    (-2.338, 0.121, None),
    (-1.996, 1.0, 1.6612),
    (-4.237, 0.1, None),
    (0.0, 0.4, 1.5168),
    (0.0, 2.105, None),  # 15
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

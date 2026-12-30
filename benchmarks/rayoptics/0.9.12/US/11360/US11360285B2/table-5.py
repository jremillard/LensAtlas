"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.061  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.022248, -0.005073, 0.000539, -2.2e-05, 0.0),
    4: (0.0, 0.015053, 0.008656, 0.008486, -0.004581, 0.000534),
    5: (0.0, 0.005118, 0.016724, -0.00187, -0.000267, 0.0),
    6: (0.0, 0.05904, 0.027168, 0.0, 0.0, 0.0),
    10: (0.0, -0.003894, 0.003384, -0.002718, 0.000683, 0.0),
    11: (0.0, -0.027791, 0.049663, -0.020176, 0.00389, 0.0),
    12: (0.0, -0.003688, 0.051273, -0.024811, 0.005314, 0.0),
    13: (0.0, 0.029963, 0.001522, -0.001976, 0.000338, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.238, 0.697, 1.7725),  # 1
    (2.934, 1.903, None),
    (-9.241, 0.5, 1.5348),
    (2.518, 0.334, None),
    (3.128, 2.577, 1.6612),  # 5
    (4.0, 0.606, None),
    (0.0, 0.032, None),
    (-8.552, 1.523, 1.7725),
    (-2.347, 0.1, None),
    (5.745, 2.088, 1.5311),  # 10
    (-1.826, 0.113, None),
    (-1.761, 0.927, 1.6612),
    (-2.854, 0.1, None),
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

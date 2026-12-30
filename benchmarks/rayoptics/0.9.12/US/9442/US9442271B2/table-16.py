"""Miniature camera lens, 5 elements, 4.4835 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0483, 0.012631, -0.019755, 0.012597, -0.035973, 0.0),
    2: (14.112, -0.0037416, -0.0080282, -0.045471, 0.013632, 0.0),
    4: (0.0, 0.053665, 0.036551, -0.057784, 0.045325, 0.0),
    5: (9.0247, 0.020475, 0.067807, -0.07465, 0.061686, 0.0),
    6: (0.0, -0.12193, -0.022005, 0.073917, -0.062284, 0.0),
    7: (0.0, -0.056702, -0.095211, 0.073606, -0.022625, 0.0),
    8: (-121.95, 0.013333, -0.050139, -0.051072, 0.044143, -0.010953),
    9: (-65.026, 0.025074, -0.033943, 0.0079627, -0.00065855, 2.9345e-06),
    10: (-4.4012, -0.080562, 0.020923, -0.0039704, 0.00048088, -2.4947e-05),
    11: (-4.8353, -0.050673, 0.010074, -0.0016464, 0.00013496, -4.7044e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.64, 0.682, 1.534),  # 1
    (-8.234, 0.05, None),
    (0.0, 0.055, None),
    (-14.096, 0.4, 1.614),
    (3.533, 0.41, None),  # 5
    (7.118, 0.4, 1.534),
    (6.161, 0.305, None),
    (-4.614, 0.887, 1.614),
    (-5.352, 0.05, None),
    (1.699, 0.661, 1.534),  # 10
    (1.375, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.714, None),  # 13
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

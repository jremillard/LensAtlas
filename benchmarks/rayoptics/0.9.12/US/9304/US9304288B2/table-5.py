"""Miniature camera lens, 5 elements, 3.8 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.076166, -0.053568, 0.036654, -0.050448, 0.0, 0.0),
    3: (0.0, 0.041291, -0.11383, 0.0947, -0.047148, 0.0, 0.0),
    4: (0.0, -0.042799, -0.01992, 0.026938, -0.020766, 0.0, 0.0),
    5: (0.0, -0.17022, 0.085667, -0.05566, 0.0043484, 0.0, 0.0),
    6: (0.0, -0.045791, 0.019374, 0.02114, -0.014921, 0.0, 0.0),
    7: (0.0, -0.033414, -0.038239, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.046627, 0.024536, -0.09594, 0.056186, -0.016881, 0.0),
    9: (-3.8174, -0.046764, 0.071232, -0.031929, 0.0080984, -0.00082343, 0.0),
    10: (0.0, -0.096331, 0.032101, -0.0053965, 0.00041544, 0.0, 0.0),
    11: (-5.608, -0.074646, 0.032094, -0.0093263, 0.0016581, -0.00016502, 6.8216e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-60.888, 0.701, 1.531),
    (-1.684, 0.13, None),
    (4.105, 0.416, 1.632),
    (1.568, 0.268, None),  # 5
    (4.134, 0.723, 1.531),
    (9.835, 0.345, None),
    (-4.126, 0.767, 1.531),
    (-0.91, 0.091, None),
    (7.4, 0.596, 1.531),  # 10
    (0.875, 0.379, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.84, None),  # 13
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

"""Miniature camera lens, 4 elements, 9.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-0.18, 0.00133, -0.0012, 0.00144, -0.00172, 0.000906, -0.000235, 2.32e-05),
    5: (25.1, 0.0182, -0.00552, 0.000708, 0.000584, 7.92e-05, -0.000236, 6.13e-05),
    6: (99.0, -0.0321, 0.0143, -0.00197, -0.000448, 0.000123, -5.25e-05, 3.04e-05),
    7: (-0.391, -0.066, 0.0387, -0.012, -0.000544, -0.00221, 0.00126, 0.0),
    8: (-52.1, 0.0471, -0.0266, 0.0138, -0.00776, -0.000438, 0.000855, 1.1e-05),
    9: (-72.8, -0.0108, -0.00208, -0.00587, 0.00623, -0.00248, 7.56e-05, 9.39e-05),
    10: (0.426, -0.112, -0.00372, -0.00678, 0.00826, -0.00312, 2.47e-05, 5.47e-13),
    11: (0.509, -0.0667, -0.0163, 0.0155, -0.00531, 0.000172, 0.000152, 6.41e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.544, 1.6349),  # 1
    (0.0, 1.544, 1.6349),
    (0.0, 1.1194, None),
    (3.0, 1.4, 1.535),
    (-8.8982, 0.1481, None),  # 5
    (-250.0, 0.6926, 1.615),
    (2.6655, 0.3965, None),
    (-6.9257, 0.9734, 1.6714),
    (-9.1355, 0.04, None),
    (2.1, 0.7968, 1.615),  # 10
    (2.4196, 4.0062, None),
    (0.0, 0.21, 1.5441),
    (0.0, 1.16, None),  # 13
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

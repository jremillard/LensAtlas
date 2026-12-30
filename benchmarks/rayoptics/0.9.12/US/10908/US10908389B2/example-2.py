"""Miniature camera lens, 6 elements, 5.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.181, 0.009, 0.002, -0.003, 0.032, 0.065, 0.055, -0.02),
    2: (0.501, -0.225, 0.919, -1.919, 2.344, -1.753, 0.749, -0.144),
    3: (22.622, -0.319, 1.386, -2.922, 3.785, -2.975, 1.321, -0.255),
    4: (5.366, -0.215, 0.864, -1.81, 2.868, -2.943, 2.011, -0.615),
    5: (-0.949, -0.306, 0.452, -0.225, 0.015, 0.246, -0.233, 0.054),
    6: (-0.949, -0.306, 0.452, -0.225, 0.015, 0.246, -0.233, 0.054),
    7: (95.868, -0.085, -0.071, 0.154, -0.13, 0.066, -0.015, 0.0),
    8: (-23.337, -0.042, -0.103, 0.172, -0.149, 0.081, -0.024, 0.003),
    9: (-7.429, 0.067, -0.263, 0.274, -0.19, 0.076, -0.014, 0.001),
    10: (61.416, -0.056, -0.058, 0.087, -0.058, 0.019, -0.003, 0.0),
    11: (8.234, -0.446, 0.373, -0.166, 0.043, -0.006, 0.0, 0.0),
    12: (0.596, -0.329, 0.268, -0.157, 0.06, -0.016, 0.002, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.411, 0.755, 1.544),  # 1
    (9.632, 0.05, None),
    (8.218, 0.23, 1.65),
    (2.549, 0.327, None),
    (4.18, 0.23, 1.544),  # 5
    (3.068, 0.588, None),
    (13.7, 0.35, 1.65),
    (-16.606, 0.747, None),
    (-5.039, 0.35, 1.65),
    (-19.171, 0.1, None),  # 10
    (7.63, 0.42, 1.516),
    (3.186, 0.04, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.695, None),  # 14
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

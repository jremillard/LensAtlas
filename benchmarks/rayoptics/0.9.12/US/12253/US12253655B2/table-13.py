"""Miniature camera lens, 5 elements, 6.67 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.819, 0.03418, -0.00244, 0.0062, -0.00672, 0.0041, -0.00092, -0.00037, 0.00026, -5e-05),
    2: (-99.0, -0.08565, 0.183, -0.179, 0.0695, 0.04174, -0.07078, 0.03959, -0.01063, 0.00116),
    3: (-21.39, -0.1487, 0.3027, -0.1649, -0.3144, 0.8044, -0.8574, 0.5071, -0.1619, 0.02182),
    4: (-3.599, -0.05408, 0.1629, 0.0451, -0.5885, 1.117, -0.9788, 0.3236, 0.07505, -0.05805),
    5: (-3.817, -0.05298, 0.14, -0.3375, 0.8252, -1.602, 1.983, -1.44, 0.559, -0.08966),
    6: (-56.83, -0.02245, 0.1149, -0.1256, 0.1604, -0.3163, 0.4124, -0.2827, 0.0957, -0.01273),
    7: (7.826, -0.0052, -0.03994, 0.2144, -0.5216, 0.7116, -0.5981, 0.3014, -0.08205, 0.00921),
    8: (-2.37, 0.03207, -0.05103, 0.01535, 0.04201, -0.06592, 0.0456, -0.01782, 0.00389, -0.00037),
    9: (-2.424, 0.2058, -0.2445, 0.01466, 0.2313, -0.2449, 0.1241, -0.03482, 0.00521, -0.00033),
    10: (-2.433, 0.1869, -0.1983, 0.04555, 0.0631, -0.06113, 0.0253, -0.00573, 0.0007, -4e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.844, 1.1934, 1.54),  # 1
    (-26.515, 0.1088, None),
    (14.382, 0.2597, 1.66),
    (3.084, 1.3197, None),
    (-3.126, 0.26, 1.54),  # 5
    (-6.312, 0.7417, None),
    (-6.431, 0.9799, 1.66),
    (-2.7, 0.3066, None),
    (-1.703, 0.4381, 1.54),
    (-3.6, 0.3371, None),  # 10
    (0.0, 0.11, None),
    (0.0, 0.345, None),  # 12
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

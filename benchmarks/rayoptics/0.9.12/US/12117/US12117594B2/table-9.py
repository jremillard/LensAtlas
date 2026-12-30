"""Miniature camera lens, 7 elements, 6.44 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.09, 0.0134, -0.00301, 0.00434, -0.00408, 0.0024, -0.00087, 0.000188, -2.2e-05, 1.07e-06),
    2: (6.69, -0.00635, 0.00187, 0.00463, -0.00746, 0.00573, -0.00258, 0.000688, -0.0001, 6.13e-06),
    3: (-26.2, -0.028, 0.0109, 0.00438, -0.0117, 0.0105, -0.00543, 0.00168, -0.000284, 2.04e-05),
    4: (-8.03, -0.02, 0.00882, 0.00233, -0.0065, 0.00469, -0.00193, 0.000515, -9.16e-05, 9.2e-06),
    5: (37.2, -0.0186, 0.0154, -0.039, 0.0517, -0.0434, 0.0227, -0.00715, 0.00124, -8.83e-05),
    6: (62.2, -0.0286, 0.00662, -0.00447, 5.49e-06, 0.00197, -0.00141, 0.000476, -8.28e-05, 6.04e-06),
    7: (46.5, -0.0551, 0.0229, -0.0188, 0.0126, -0.00526, 0.00146, -0.000272, 3.07e-05, -1.48e-06),
    8: (-48.8, -0.046, 0.0317, -0.0284, 0.016, -0.00557, 0.00125, -0.000182, 1.54e-05, -5.76e-07),
    9: (-98.0, -0.0052, 0.0346, -0.0325, 0.0147, -0.00405, 0.000715, -7.98e-05, 5.12e-06, -1.44e-07),
    10: (5.37, -0.0128, 0.0215, -0.0152, 0.00558, -0.00127, 0.000192, -1.86e-05, 1.04e-06, -2.51e-08),
    11: (-14.0, 0.0321, -0.019, 0.00564, -0.00148, 0.000297, -3.91e-05, 3.08e-06, -1.28e-07, 2.08e-09),
    12: (8.41, 0.0249, -0.00945, 0.000837, 9.7e-05, -3.49e-05, 4.38e-06, -3.03e-07, 1.14e-08, -1.8e-10),
    13: (-59.8, -0.0568, 0.0106, -0.00162, 0.000275, -3.55e-05, 2.88e-06, -1.38e-07, 3.61e-09, -3.97e-11),
    14: (-5.67, -0.033, 0.00725, -0.00131, 0.000176, -1.6e-05, 9.55e-07, -3.54e-08, 7.42e-10, -6.71e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.1785, 0.945, 1.55),  # 1
    (24.768, 0.3, None),
    (6.4643, 0.3015, 1.67),
    (3.7184, 0.5241, None),
    (23.2102, 0.8106, 1.54),  # 5
    (-16.7378, 0.3532, None),
    (-14.5398, 0.5564, 1.67),
    (-33.5892, 0.3643, None),
    (-8.2713, 0.5667, 1.55),
    (-9.9843, 0.1, None),  # 10
    (3.1178, 0.857, 1.54),
    (11.8192, 0.8872, None),
    (5.9656, 0.6, 1.54),
    (1.9306, 0.5069, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.5122, None),  # 16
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

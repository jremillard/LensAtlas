"""Miniature camera lens, 6 elements, 5.52 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0185, 0.00498, -0.00364, 0.0154, -0.0135, 0.00616, 0.0, 0.0),
    2: (0.0, 0.0617, -0.0638, 0.101, -0.0717, 0.0196, 0.000699, 0.0),
    3: (-24.5, 0.0366, -0.0324, 0.107, -0.0961, 0.0367, -0.000167, 0.0),
    4: (-0.579, 0.0307, -0.0132, 0.472, -1.5, 2.85, -2.8, 1.19),
    5: (17.6, -0.177, -0.0643, 0.382, -0.651, 0.486, -0.0707, -0.0428),
    6: (-10.9, -0.188, 0.000584, 0.202, -0.33, 0.244, -0.0615, 0.0),
    7: (10.7, -0.0854, -0.0198, 0.0422, -0.0309, 0.0106, -0.00179, 0.0),
    8: (5.22, 0.0198, -0.000817, -0.000853, -0.00017, -1.56e-05, -3.85e-06, 0.0),
    9: (0.0, -0.023, -0.000949, 6.98e-05, 2.79e-05, 8.39e-06, 2.38e-06, 0.0),
    10: (-16.4, -0.0284, 0.00235, -0.00141, 0.000168, 1.3e-05, -4.07e-06, 0.0),
    11: (-219.0, -0.0816, 0.0622, -0.0285, 0.00755, -0.00115, 9.51e-05, -3.39e-06),
    12: (-1.29e+26, -0.131, 0.076, -0.0235, 0.00393, -0.000325, 1.02e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.461, 0.843, 1.547),  # 1
    (82.619, 0.036, None),
    (12.645, 0.2, 1.658),
    (2.608, 1.044, None),
    (6.829, 0.23, 1.658),  # 5
    (4.92, 0.517, None),
    (-4.099, 0.263, 1.547),
    (-3.96, 0.03, None),
    (-78.57, 0.879, 1.547),
    (2.539, 0.19, None),  # 10
    (6.831, 0.562, 1.658),
    (-80.537, 0.03, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.487, None),  # 14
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

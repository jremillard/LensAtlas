"""Miniature camera lens, 6 elements, 4.94 mm, f/1.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-11.3261, 0.06887, -0.048779, 0.02623, -0.01039, 0.002114, -0.00016005, 0.0, 0.0, 0.0),
    3: (-8.0149, -0.01575, -0.0094718, -0.00046, 0.002295, -0.00068, 7.8794e-05, 0.0, 0.0, 0.0),
    4: (-18.6059, -0.00032, -0.012041, -0.00565, 0.00903, -0.00287, 0.00028514, 0.0, 0.0, 0.0),
    5: (-49.7083, 0.018791, -0.063938, 0.047068, -0.01854, 0.003786, -0.00031759, 0.0, 0.0, 0.0),
    6: (-46.0113, 0.022335, -0.066118, 0.04623, -0.01972, 0.005197, -0.00055887, 0.0, 0.0, 0.0),
    7: (-7.5334, -0.00133, 0.0004679, -0.01028, 0.00919, -0.00333, 0.00057826, 0.0, 0.0, 0.0),
    8: (-68.831, -0.03083, 0.01571, -0.01648, 0.011324, -0.00547, 0.0013359, -0.00011, 0.0, 0.0),
    9: (-68.9, -0.07021, 0.026625, -0.01422, 0.006774, -0.00229, 0.00042501, -2.7e-05, 0.0, 0.0),
    10: (0.0, -0.08895, 0.00124, 0.024259, -0.06082, 0.054631, -0.02645, 0.007109, -0.00098, 5.4201e-05),
    11: (0.0, -0.07888, 0.11084, -0.13093, 0.082522, -0.032439, 0.008102, -0.00123, 0.000103, -3.6507e-06),
    12: (-0.6464, -0.40903, 0.21433, -0.098964, 0.038497, -0.01043, 0.001811, -0.00019, 1.13e-05, -2.8458e-07),
    13: (-3.5473, -0.20161, 0.11225, -0.04616, 0.012727, -0.0021724, 0.000213, -1e-05, 9.44e-08, 6.203e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4334, None),  # 1
    (2.5939, 0.699, 1.59),
    (4.0272, 0.2509, None),
    (4.5129, 0.6859, 1.54),
    (-25.4077, 0.0345, None),  # 5
    (5.4978, 0.2645, 1.67),
    (3.0323, 0.5928, None),
    (-52.7027, 0.6803, 1.72),
    (-72.0265, 0.3566, None),
    (2.4779, 0.5923, 1.54),  # 10
    (3.8526, 0.4667, None),
    (2.2246, 0.5704, 1.54),
    (1.4676, 0.4, None),
    (0.0, 0.1265, 1.52),
    (0.0, 0.6622, None),  # 15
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

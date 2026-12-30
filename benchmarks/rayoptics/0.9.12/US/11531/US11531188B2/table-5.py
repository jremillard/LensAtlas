"""Miniature camera lens, 7 elements, 4.5279 mm, f/1.8953. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.266071, 0.0348007, -0.0083869, 0.00150845, -0.000153475, 6.41741e-06, 0.0),
    2: (-1.01817, -0.00534179, 0.0185838, -0.00939753, 0.00244157, -0.000217583, 0.0),
    3: (-2.64697, -0.0282684, 0.0174984, -0.00766512, 0.00165418, -0.000123781, 0.0),
    4: (-11.9299, -0.00174543, -0.00650626, 0.0019558, -0.0002963, 1.71864e-05, 0.0),
    6: (0.170443, 0.02711, -0.0101686, 0.00328378, 0.000845885, -0.000680036, 0.000122376),
    7: (0.249301, 0.0413725, -0.0735554, 0.0764984, -0.0428154, 0.0123029, -0.0014459),
    8: (20.4746, 0.0220051, -0.081893, 0.0948505, -0.0548791, 0.0155955, -0.00182366),
    9: (-7.14756, 0.00938008, -0.0296526, 0.0373411, -0.0211181, 0.00623318, -0.000759993),
    12: (283.457, 0.0169911, -0.0266225, 0.0145464, -0.00672806, 0.00182078, -0.000200646),
    13: (-10.0, 0.00543304, -0.0286994, 0.017862, -0.00617396, 0.00114628, -8.60263e-05),
    14: (-0.310456, -0.0994554, 0.0143312, 0.000413219, -0.000265807, 2.86489e-05, -1.6697e-06),
    15: (-6.26085, -0.0428858, 0.00869099, -0.00093967, 4.80754e-05, 3.01068e-07, -1.02613e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.549, 0.7273, 1.53113),  # 1
    (3.6218, 0.2, None),
    (2.3342, 1.6013, 1.53113),
    (-4.7294, 0.0712, None),
    (0.0, 0.1288, None),  # 5
    (3.5208, 1.6169, 1.53113),
    (-4.4063, 0.1, None),
    (-7.7044, 0.4317, 1.65096),
    (4.4573, 0.2, None),
    (22.6884, 0.3035, 1.53113),  # 10
    (25.9476, 0.2, None),
    (-32.3231, 1.2855, 1.65096),
    (-2.5725, 0.1202, None),
    (4.1734, 0.5175, 1.65096),
    (1.5065, 0.8531, None),  # 15
    (0.0, 0.4, 1.5168),
    (0.0, 0.566, None),  # 17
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

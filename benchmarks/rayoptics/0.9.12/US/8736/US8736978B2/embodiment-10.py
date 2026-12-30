"""Miniature camera lens, 5 elements, 3.67 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.40468, -0.027068, 0.062377, -0.1989, 0.27472, -0.17191, -0.028832),
    3: (-1.0, -0.11952, 0.32896, -0.45378, 0.071794, 0.21453, -0.16955),
    4: (-49.702, -0.30175, 0.93511, -1.4583, 1.0298, -0.33298, 0.040319),
    5: (-3.7352, -0.28232, 0.83812, -1.0903, 0.67605, -0.16823, 0.016355),
    6: (-38.491, -0.097542, 0.058127, -0.091393, 0.15705, -0.18998, 0.073006),
    7: (-1.0, -0.12552, 0.10985, -0.29022, 0.35344, -0.25672, 0.07065),
    8: (-1.0665, -0.11784, 0.13087, -0.14567, 0.10782, -0.06348, 0.012316),
    9: (-3.1447, -0.12714, 0.081474, -0.030397, 0.013963, -0.00051897, -0.00080506),
    10: (-88.362, -0.070998, 0.0054265, 0.0035183, -0.00015988, -9.2967e-05, 6.0446e-06),
    11: (-7.7358, -0.08915, 0.034976, -0.012145, 0.0027162, -0.00034575, 1.8442e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.16, None),  # 1
    (1.705, 0.456, 1.544),
    (14.129, 0.143, None),
    (6.571, 0.25, 1.64),
    (2.082, 0.25, None),  # 5
    (3.372, 0.453, 1.544),
    (24.498, 0.506, None),
    (-2.81, 0.694, 1.544),
    (-0.794, 0.23, None),
    (-5.637, 0.328, 1.544),  # 10
    (1.059, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.594, None),  # 13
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

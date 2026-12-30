"""Wide-angle lens, 7 elements, 4.469 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    3: (-1.5573, -0.0063405, -0.0014399, -0.0062927, 0.010956, -0.0082678, 0.0034433, -0.00081542, 0.00010256, -5.3078e-06, 0.0),
    4: (112.34, 0.00015055, -0.016642, 0.023673, -0.019474, 0.0099161, -0.003155, 0.00061053, -6.5736e-05, 3.0198e-06, 0.0),
    13: (-0.007708, 0.00071035, -0.00046963, 0.00012993, -2.1571e-05, 1.8278e-06, -2.2763e-08, -6.9127e-09, 3.4291e-10, 0.0, 0.0),
    14: (11.514, -0.0047822, -0.00023741, 5.9256e-05, -5.7466e-06, -3.3915e-07, 1.7632e-07, -2.2004e-08, 1.367e-09, -4.3299e-11, 5.5824e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-93.673, 1.785, 1.5891),  # 1
    (2.74, 1.753, None),
    (-8.561, 1.019, 1.7015),
    (-52.455, 0.385, None),
    (10.997, 1.504, 1.7725),  # 5
    (-8.089, 0.339, None),
    (26.666, 1.705, 1.5891),
    (-8.998, 0.198, None),
    (6.725, 2.834, 1.5928),
    (-3.602, 0.0, None),  # 10
    (-3.602, 0.756, 1.7847),
    (38.658, 1.371, None),
    (-577.442, 3.632, 1.5891),
    (-35.721, 0.05, None),
    (0.0, 0.7, 1.5168),  # 15
    (0.0, 1.198, None),  # 16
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

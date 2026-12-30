"""Wide-angle lens, 7 elements, 1.357 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.068  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (144.796, 6.5174e-05, -0.00024829, 1.9021e-05, -6.6327e-07, 3.6893e-09),
    4: (-0.8729, 0.015796, 0.00034639, 0.00015553, -0.00019169, 3.5898e-06),
    7: (99.7944, -0.0037576, -0.00022886, -0.0014361, -9.6578e-05, 3.7072e-05),
    8: (-95.8771, 0.0031759, -0.0043976, -0.0063088, -0.0025447, 0.0059209),
    10: (2.8406, 0.0038452, -0.0067443, 0.010638, -0.014587, 0.011203),
    11: (-0.839, -0.064262, -0.026107, -0.040523, 0.025154, -0.002847),
    12: (1.3272, -0.0075228, 0.00037562, 0.00068737, 9.2191e-05, -4.5149e-05),
    13: (-10.9189, 0.00038191, 0.0018366, 7.2802e-05, -1.4974e-05, 2.494e-06),
    14: (0.6551, 0.0079904, 0.00122, 0.00062564, -0.00012549, 3.5042e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.0, 1.1275, 1.77),  # 1
    (4.0, 2.8003, None),
    (54.4, 0.83, 1.51),
    (1.46, 1.9, None),
    (11.6, 1.89, 1.92),  # 5
    (-6.7, 0.1, None),
    (-18.9, 0.7, 1.51),
    (11.5, 0.05, None),
    (0.0, 0.1, None),
    (3.6, 2.2, 1.53),  # 10
    (-1.3, 0.55, 1.64),
    (-16.0, 0.26, None),
    (4.0, 1.8, 1.53),
    (-3.8, 1.05, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 0.2, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.82, None),  # 18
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

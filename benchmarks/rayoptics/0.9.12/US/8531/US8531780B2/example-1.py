"""Miniature camera lens, 4 elements, 4.28 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.43102, 0.0174779, -0.00302481, 0.000181707, -4.60041e-06, 3.81796e-09, 0.0, 0.0),
    2: (-1.09749, 0.0295326, 0.000368437, -0.00214703, 0.000686435, -0.000119256, 7.34067e-06, 0.0),
    3: (-1.25703, 0.012017, 0.00200949, -0.000575803, 0.000987197, -0.000672827, 0.00024422, -3.06762e-05),
    4: (-0.392373, 0.00481412, 0.00497586, -0.00295555, 0.00115838, -5.32378e-05, -6.5362e-05, 1.09514e-05),
    6: (-1.0, -0.156046, 0.105709, -0.0501661, 0.0187024, -0.00997343, 0.00466106, -0.000938111),
    7: (-9.8442, -0.0741998, 0.0419767, -0.00134813, -0.00593645, 0.00202829, -3.64834e-05, -7.14048e-05),
    8: (-1.0, -0.00583217, -0.0148447, 0.0212493, -0.00611528, -0.000705078, 0.000649436, -9.96671e-05),
    9: (-0.745177, 0.0146532, 0.00624519, -0.00511967, 0.00465652, -0.00206127, 0.000475093, -4.91615e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1637, 0.992, 1.53),  # 1
    (1.13075, 4.145, None),
    (2.66454, 1.005, 1.53),
    (-6.7714, 0.093, None),
    (0.0, 0.782, None),  # 5
    (17.4718, 0.317, 1.632),
    (2.2027, 0.16, None),
    (8.2792, 0.807, 1.53),
    (-3.0133, 3.0, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.5, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.603, None),  # 13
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

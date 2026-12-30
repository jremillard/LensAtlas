"""Wide-angle lens, 6 elements, 3.118 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (2.8511, -0.062418, 0.010514, -0.18248, 0.57788, -1.0077, 1.0641, -0.67079, 0.23222, -0.034283),
    2: (0.214, 0.025692, -0.3264, 1.5653, -4.4736, 7.245, -5.5101, -0.20341, 3.1307, -1.468),
    3: (-39.6415, 0.014272, 0.051665, -1.7875, 9.1087, -26.186, 46.027, -48.532, 28.218, -6.9669),
    4: (14.1, 0.13614, -1.2366, 7.1738, -29.033, 78.753, -139.33, 154.94, -98.409, 27.293),
    6: (-8.9746, 0.13401, -0.99319, 5.5443, -21.227, 53.227, -86.004, 86.084, -48.385, 11.656),
    7: (2.2254, -0.082519, 0.12386, 0.63683, -3.5072, 7.6729, -8.0261, 2.8746, 1.3562, -1.0154),
    8: (-88.8929, -0.26624, 0.57722, -0.90223, 0.51845, 0.73609, -1.2313, 0.30097, 0.44495, -0.24457),
    9: (-3.3519, -0.10467, 0.13195, 0.51505, -2.5508, 5.478, -6.8069, 5.0404, -2.0658, 0.36024),
    10: (-46.9022, -0.039475, -0.39778, 2.3582, -6.8052, 11.234, -11.016, 6.3618, -1.9984, 0.26298),
    11: (-1.7766, 0.0012093, -0.16784, 0.42656, -0.80782, 1.0934, -0.97256, 0.54186, -0.16783, 0.021649),
    12: (1.3, -0.189, 0.10491, 0.0118, -0.02335, 0.0018255, 0.0059752, -0.0031058, 0.00063334, -4.7984e-05),
    13: (-5.8828, -0.17128, 0.12902, -0.067402, 0.023875, -0.0056205, 0.00083708, -7.2961e-05, 3.2788e-06, -6.0159e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6319, 0.2706, 1.546),  # 1
    (1.862, 0.4313, None),
    (-3.5608, 0.2626, 1.645),
    (-4.5641, 0.0502, None),
    (0.0, -0.026, None),  # 5
    (1.8158, 0.8775, 1.546),
    (-1.9546, 0.0765, None),
    (869.0132, 0.28, 1.645),
    (2.4985, 0.4086, None),
    (-13.5041, 0.7271, 1.536),  # 10
    (-1.3245, 0.5023, None),
    (-3.0366, 0.3666, 1.536),
    (1.7307, 0.3608, None),
    (0.0, 0.212, 1.517),
    (0.0, 0.4, None),  # 15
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

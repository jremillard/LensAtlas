"""Telephoto lens, 4 elements, 11.78 mm, f/3.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.6  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.51324, 0.00085539, 0.00066255, -0.00034726, 8.9916e-05, -1.2021e-05, 0.0, 0.0),
    2: (0.0, -0.011217, 0.0089107, -0.0036657, 0.00061405, -3.8211e-05, 0.0, 0.0),
    4: (21.886, -0.011041, 0.011259, -0.0042634, 0.00052369, 0.0, 0.0, 0.0),
    5: (-1.6527, 0.0010399, 0.0095456, -0.0043894, 0.0057039, -0.0049698, 0.0012793, 0.0),
    6: (0.0, -0.0096162, -0.0037962, 0.011706, -0.0046777, -0.0041428, 0.0035234, -0.0007753),
    7: (0.0, -0.01907, 0.0092483, -0.019858, 0.010736, -0.0039536, 0.00043037, -0.0016124),
    8: (0.0, -0.043915, -0.0073654, -0.0087782, -0.00085338, -0.0031082, 0.0054135, -0.0048377),
    9: (3.4821, -0.010001, 0.00082858, -0.0012825, 0.00058501, 0.00020171, -0.00025552, 6.3565e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.806, 1.499, 1.54),  # 1
    (21.331, 0.14, None),
    (0.0, 0.02, None),
    (10.918, 0.864, 1.66),
    (3.823, 0.345, None),  # 5
    (9.732, 1.5, 1.54),
    (5.609, 0.513, None),
    (-3.549, 1.0, 1.66),
    (-3.849, 0.889, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 4.2, None),  # 11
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

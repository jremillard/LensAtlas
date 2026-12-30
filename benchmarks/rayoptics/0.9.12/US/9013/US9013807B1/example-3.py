"""Miniature camera lens, 6 elements, 6.19 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.5777, 0.00021753, -0.0029319, -0.0029469, 0.0020522, -0.00088184, 0.00011522),
    3: (0.22196, -0.0068579, -0.0063896, 0.001115, 0.00021093, -0.00012702, 5.4616e-06),
    4: (3.0, 0.013855, -0.0053866, 0.0018352, -0.00044886, 0.00014151, -1.9779e-05),
    5: (-5.8383, 0.018232, 5.3888e-05, 0.00044522, -0.00033313, 0.00012264, -2.2809e-05),
    6: (-2.1927, 0.034008, 0.0052101, 9.0423e-05, 4.2677e-05, -4.2746e-05, 0.0),
    7: (-2.2003, 0.034452, 0.0025815, -0.00065371, 0.00016988, 1.4445e-05, 0.0),
    8: (3.0, -0.018105, 0.0010077, -0.0013154, 0.00017696, -2.5266e-05, -7.7589e-07),
    9: (-20.0, -0.0033831, -0.0012064, -0.00011147, 2.2617e-06, 3.6559e-06, 0.0),
    10: (-9.5733, 0.00052608, 0.00026938, 8.0696e-05, -4.0573e-06, -1.3351e-06, 0.0),
    11: (-10.816, -0.0072495, 0.0020069, -0.00034114, 4.8968e-05, -3.2403e-06, 3.5958e-08),
    12: (-1.0, -0.026303, 0.0015878, 6.3901e-05, -4.6176e-06, -1.2845e-07, 6.7252e-09),
    13: (-12.13, -0.0092037, 0.0004573, -1.9062e-05, 7.1773e-07, -4.2842e-08, 9.7024e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.158, None),  # 1
    (3.973, 1.438, 1.565),
    (-4.544, 0.05, None),
    (32.85, 0.28, 1.65),
    (5.671, 0.982, None),  # 5
    (-1.303, 0.281, 1.65),
    (-1.492, 0.159, None),
    (13.65, 0.851, 1.565),
    (-5.506, 0.204, None),
    (-1.988, 0.484, 1.65),  # 10
    (-2.218, 0.9, None),
    (-73.068, 0.719, 1.565),
    (2.839, 0.65, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.404, None),  # 15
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

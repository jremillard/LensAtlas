"""Miniature camera lens, 5 elements, 3.075 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (1.9242, -0.10939, 0.98433, -10.117, 59.216, -217.78, 503.76, -713.47, 565.01, -192.0),
    2: (11.448, -0.048863, 0.10701, -2.1354, 14.53, -60.004, 149.82, -224.2, 184.32, -64.193),
    3: (-27.66, -0.18952, 0.21983, -2.1485, 7.13, -15.203, 18.583, -11.478, 0.74089, 2.4559),
    4: (6.9662, -0.15141, 0.17823, -0.56823, 0.79169, -0.34547, -0.80908, 1.887, -1.7156, 0.61859),
    5: (35.335, -0.078799, -0.07543, 0.714, -1.4206, 0.55813, 2.8179, -5.1729, 3.5568, -0.90031),
    6: (0.67409, -0.092378, -0.21947, 0.93621, -2.6883, 5.4613, -7.2643, 5.9576, -2.6653, 0.49135),
    7: (3.457, 0.20213, -0.39623, 0.39965, -0.35399, 0.22201, -0.089243, 0.020281, -0.001996, 1.9194e-05),
    8: (3.4601, 0.10253, 0.016169, -0.25522, 0.28495, -0.16968, 0.060623, -0.012792, 0.001463, -6.983e-05),
    9: (-1.4665, -0.6449, 0.52496, -0.3117, 0.12962, -0.035453, 0.0062128, -0.00067239, 4.1005e-05, -1.0798e-06),
    10: (-3.3391, -0.29792, 0.2541, -0.16016, 0.069277, -0.019454, 0.0034341, -0.00036593, 2.1479e-05, -5.3337e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.538, 0.45, 1.5444),  # 1
    (3.211, 0.298, None),
    (9.322, 0.22, 1.6613),
    (4.587, 0.102, None),
    (-10.152, 0.5, 1.6074),  # 5
    (-2.594, 0.614, None),
    (3.846, 0.362, 1.6359),
    (5.33, 0.177, None),
    (1.087, 0.426, 1.6153),
    (0.759, 0.5, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.308, None),  # 12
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

"""Telephoto lens, 6 elements, 2.66 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 0.1272, 0.1085, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.05752, -0.2163, 0.1711, -0.7241, 0.0, 0.0, 0.0),
    5: (0.0, -0.05608, -0.5231, 1.099, -0.9814, 0.0, 0.0, 0.0),
    6: (0.0, -0.2803, -0.5734, 1.114, -0.405, 0.0, 0.0, 0.0),
    7: (0.0, -0.1824, 0.2425, -0.283, 0.2515, 0.0, 0.0, 0.0),
    8: (0.0, 0.1537, 0.03826, -0.157, 0.05545, 0.0, 0.0, 0.0),
    9: (0.0, 0.2463, -0.1849, -0.07733, 0.16, -0.09253, 0.02587, -0.003029),
    10: (0.0, -0.2396, 0.1424, -0.2598, 0.3013, -0.1833, 0.05917, -0.008148),
    11: (0.0, -0.0171, -0.1611, 0.123, -0.03237, -0.007528, 0.005101, -0.0006493),
    12: (0.0, -0.002771, -0.05158, 0.06045, -0.02197, -0.002753, 0.002858, -0.0003947),
    13: (0.0, -0.2035, 0.06654, -0.01453, 0.001114, -0.0005971, 0.0002974, -3.965e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (65.0, 0.295, 1.5371),  # 1
    (4.007, 0.462, None),
    (0.0, 0.0, None),
    (10.906, 0.564, 1.5371),
    (-1.851, 0.027, None),  # 5
    (6.504, 0.554, 1.5371),
    (-1.405, 0.029, None),
    (-16.734, 0.25, 1.6689),
    (2.5, 0.604, None),
    (2.163, 0.25, 1.5371),  # 10
    (2.143, 0.282, None),
    (19.465, 0.25, 1.6689),
    (2.059, 0.16, None),
    (0.0, 0.21, 1.5187),
    (0.0, 0.467, None),  # 15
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

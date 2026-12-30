"""Telephoto lens, 5 elements, 5.51 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0458, -0.00267, -0.02386, 0.11076, -0.34819, 0.66215, -0.78704, 0.56721, -0.2271, 0.038721),
    2: (-12.7583, 0.063229, -0.04499, -0.04997, 0.36829, -0.89131, 1.2278, -0.99995, 0.44817, -0.08516),
    3: (-98.0, 0.064997, -0.14071, 0.42873, -0.74664, 0.7572, -0.30827, -0.26843, 0.42874, -0.17461),
    4: (-0.8504, 0.054345, 0.26876, -2.4274, 18.88, -78.736, 199.42, -304.03, 256.46, -91.648),
    5: (-9.0198, 0.21866, -0.14396, 3.1646, -15.231, 44.24, -80.607, 88.736, -53.7, 13.695),
    6: (-23.1311, 0.25732, 0.10961, 0.38398, 0.1153, -6.4076, 22.432, -37.036, 30.55, -10.066),
    7: (-1.6542, -0.00234, 0.051551, -0.40841, 0.80696, -0.88734, 0.57572, -0.23465, 0.061232, -0.0078),
    8: (-0.9673, 0.23154, -0.86167, 1.3909, -1.2196, 0.53627, -0.04648, -0.06264, 0.02698, -0.00349),
    9: (-0.0993, 0.05021, -1.2227, 2.9297, -3.3889, 2.2841, -0.93846, 0.23171, -0.03156, 0.001818),
    10: (-97.1008, -0.34612, 0.21533, 0.092393, -0.24238, 0.17953, -0.07257, 0.017159, -0.00224, 0.000125),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4037, 0.8465, 1.55),  # 1
    (-11.4872, 0.2394, None),
    (79.5062, 0.2034, 1.67),
    (2.0592, 0.3648, None),
    (-9.1626, 0.2074, 1.55),  # 5
    (-8.9733, 1.1864, None),
    (-2.1762, 0.6953, 1.67),
    (-1.3589, 0.0384, None),
    (-1.8064, 0.3106, 1.54),
    (10.5883, 0.2566, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3911, None),  # 12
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

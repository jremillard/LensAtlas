"""Projection lens, 13 elements, 6.88 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 1.84452e-05, 3.8969759e-09, -4.156304e-11, 3.76177e-14, 4.255158e-17, -8.673124e-20, 4.1814714e-23),
    2: (0.0, -2.740758e-05, 1.96457e-07, -1.10146e-10, -1.8478e-12, 4.08194e-15, -1.68406e-18, -2.61457e-21),
    7: (0.0, 0.000155098, 4.76688e-07, -2.711809e-09, -1.846338e-11, -1.05529e-13, 1.402946e-18, 4.003488e-18),
    8: (0.0, 0.00020515958, 3.2798852e-07, -1.4012442e-09, -6.1800932e-11, -4.1146619e-13, 4.2128063e-15, -5.0116886e-19),
    23: (9.6548, 2.609278e-05, 4.877031e-07, 3.936323e-08, -2.1622675e-10, -7.0692107e-11, 2.964878e-12, -3.4508637e-14),
    24: (0.0, 0.000170005004, -3.5921082e-06, 3.0429385e-07, -8.9582332e-09, 1.0963808e-10, 4.275925e-13, -1.3636601e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-508.4628, 4.78, 1.525279),  # 1
    (22.473, 7.5859, None),
    (48.5448, 1.9267, 1.846663),
    (22.7058, 4.0303, None),
    (47.3721, 1.7692, 1.568882),  # 5
    (14.4793, 1.378, None),
    (22.9313, 2.5584, 1.607265),
    (21.3923, 8.2923, None),
    (-15.2335, 1.312, 1.496997),
    (31.8029, 1.7422, None),  # 10
    (442.136, 2.7459, 1.805181),
    (-38.0691, 0.1723, None),
    (22.2031, 7.5543, 1.59551),
    (-67.9256, 9.4496, None),
    (24.7114, 5.6374, 1.523073),  # 15
    (-8.7947, 0.53, 1.8348),
    (125.8937, 0.1797, None),
    (14.8533, 2.8606, 1.59551),
    (-14.9614, 0.3301, None),
    (-20.2317, 0.54, 1.801004),  # 20
    (9.6393, 3.14, 1.487489),
    (-56.2764, 0.0917, None),
    (32.3994, 4.1226, 1.497103),
    (-14.3817, 21.2126, None),
    (0.0, 1.05, 1.5168),  # 25
    (0.0, 1.1, None),  # 26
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

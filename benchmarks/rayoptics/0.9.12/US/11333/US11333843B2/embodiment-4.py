"""Miniature camera lens, 4 elements, 1.05 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.053  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-10.255, 3.3108, -26.152, 352.87, -8906.6, 79421.0, -317140.0, -1044900.0),
    3: (7.3889, -5.1378, 17.969, -1145.4, 13667.0, -82495.0, 259270.0, 204890.0),
    4: (-0.59214, -4.1384, 133.41, -1762.4, 15536.0, -77439.0, 232930.0, 275210.0),
    5: (-0.11041, -4.7337, 119.21, -1299.8, 8664.1, -33753.0, 52237.0, 7711.4),
    6: (48.19, 2.8157, -26.086, 152.41, -4510.9, 50996.0, -291070.0, 471050.0),
    7: (-3.2152, 5.7483, -78.456, 832.78, -5081.6, 14085.0, -4759.1, -34571.0),
    8: (-13.414, 0.20824, -74.728, 870.57, -4788.6, 13223.0, -12874.0, -8554.1),
    9: (-4.9119, -4.1102, 16.484, -39.907, 33.662, 67.877, -153.92, -70.895),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.015, None),  # 1
    (0.654, 0.321, 1.54),
    (-1.299, 0.08, None),
    (-0.296, 0.138, 1.64),
    (-0.563, 0.02, None),  # 5
    (-2.616, 0.16, 1.54),
    (-0.557, 0.02, None),
    (0.523, 0.15, 1.64),
    (0.372, 0.383, None),
    (0.0, 0.145, 1.52),  # 10
    (0.0, 0.1, None),  # 11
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

"""Miniature camera lens, 5 elements, 3.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0084, -0.0021, 0.0109, 0.0057, 0.0),
    2: (0.0, -0.0456, 0.1602, -0.0994, 0.0, 0.0),
    3: (0.0, -0.2037, 0.3035, -0.2414, 0.0, 0.0),
    4: (0.0, -0.2033, 0.2528, -0.1822, 0.0193, 0.0),
    5: (0.0, -0.0538, 0.0204, 0.0121, 0.0318, -0.0224),
    6: (0.0, -0.0377, -0.1047, 0.1179, -0.1157, 0.0569),
    7: (0.0, 0.0272, -0.1782, 0.2284, -0.2547, 0.1598),
    8: (-0.9827, 0.0372, -0.0918, 0.1788, -0.2169, 0.1592),
    9: (0.0, -0.4123, 0.2687, -0.1214, 0.0383, -0.0059),
    10: (-7.416, -0.1583, 0.0892, -0.0353, 0.0085, -0.0012),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.858, 0.63, 1.543),  # 1
    (22.8, 0.08, None),
    (4.089, 0.32, 1.635),
    (1.658, 0.21, None),
    (4.173, 0.59, 1.543),  # 5
    (-10.312, 0.38, None),
    (-6.405, 0.68, 1.543),
    (-1.621, 0.31, None),
    (22.423, 0.5, 1.543),
    (1.275, 0.5, None),  # 10
    (0.0, 0.3, 1.517),
    (0.0, 0.391113, None),  # 12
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

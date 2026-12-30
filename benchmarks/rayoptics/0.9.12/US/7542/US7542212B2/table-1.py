"""Zoom lens, 11 elements, 1 to 23.451 mm, f/1.9 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.277, 8.156, 2.198, 1.591, 0.305218),
    2: (5.32, 3.113, 0.981, 2.809, 0.31112),
    3: (8.129, 0.304, 3.192, 0.597, 0.324792),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.00058194, 0.00086594, -5.5031e-05, 0.00011399),
    13: (0.0, 0.0056839, 0.0029457, 0.00047431, -6.1093e-05),
    14: (0.0, -0.0083482, 0.0020003, -0.00074153, 6.3604e-05),
    19: (0.0, 0.0095742, -0.028906, 0.06084, -0.038259),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (26.175, 0.38, 1.84666),  # 1
        (8.787, 1.292, 1.6968),
        (-75.913, 0.057, None),
        (8.376, 0.759, 1.8042),
        (24.664, d5, None),  # 5
        (24.664, 0.163, 1.83481),
        (2.562, 0.821, None),
        (-3.146, 0.171, 1.7725),
        (4.377, 0.451, 1.94595),
        (-324.133, d10, None),  # 10
        (0.0, 0.418, None),
        (3.131, 0.989, 1.58313),
        (6.769, d13, None),
        (5.035, 0.532, 1.6935),
        (-7.676, 0.171, 1.92286),  # 15
        (19.501, 0.533, 1.48749),
        (-3.378, d17, None),
        (13.528, 0.38, 1.5247),
        (28.217, 1.139, None),
        (0.0, 0.535, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

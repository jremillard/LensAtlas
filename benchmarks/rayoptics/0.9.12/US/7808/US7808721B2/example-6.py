"""Zoom lens, 7 elements, 8.14 to 23.37 mm, f/1.85 to 3.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d12, d14
    1: (20.7, 3.54, 1.23, 3.18),
    2: (9.76, 6.2, 5.56, 1.24),
    3: (6.47, 17.38, 4.71, 0.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.519, 3.69695e-05, 5.65774e-08, 0.0, 3.73887e-12),
    2: (-2.161, 4.21993e-05, -1.75597e-07, 8.9731e-09, 0.0),
    3: (-0.175, -9.06679e-06, -3.5311e-07, -2.44657e-08, 2.47234e-10),
    4: (-17.775, -2.80828e-05, -1.49749e-07, -1.08247e-08, 1.49523e-10),
    5: (0.037, -3.97693e-05, -1.02246e-06, -1.04292e-09, -2.3554e-13),
    11: (-11.838, -0.000164575, -3.82233e-06, -2.40636e-07, 0.0),
    12: (-0.837, -6.41167e-05, -6.74867e-06, -4.23546e-08, -2.74519e-09),
    13: (-2.908, -0.00108544, 4.99868e-05, 0.0, 0.0),
    14: (0.0, 0.0, 4.25126e-05, 1.52833e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-22.016, 0.9, 1.43875),  # 1
        (15.461, d2, None),
        (14.701, 2.06, 1.7432),
        (-32.999, 0.1, None),
        (6.405, 2.89, 1.8061),  # 5
        (33.244, 0.5, 2.00069),
        (4.856, 1.72, None),
        (0.0, d8, None),
        (-8.94, 0.8, 1.92286),
        (-16.611, 0.18, None),  # 10
        (45.839, 2.55, 1.8061),
        (-11.009, d12, None),
        (-10.879, 1.0, 1.52542),
        (-7.731, d14, None),
        (0.0, 0.74, 1.54771),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.53, None),  # 18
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

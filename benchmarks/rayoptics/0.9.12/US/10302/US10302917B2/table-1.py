"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.073  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.06238, -0.16012, 0.03034, 0.0203, -0.01082, 0.0),
    2: (-0.48768, 0.15481, 0.94333, -7.37311, 24.55379, -44.90545, 26.46483),
    3: (-11.28293, 0.08343, -0.20916, -1.22051, 2.21642, -2.90389, 2.25426),
    4: (0.0, -0.36569, -0.83383, 9.09693, -31.08353, 38.5534, 0.0),
    6: (0.0, -0.42095, -2.48131, 16.09019, -59.54827, 0.0, 0.0),
    7: (3.13008, -0.62064, 2.38985, -11.73569, 30.43838, -35.58902, 3.40389),
    8: (0.0, -1.31076, 3.57725, -13.73857, 25.43772, -16.78123, -16.14668),
    9: (-0.18484, -0.81683, 2.16519, -5.16297, 8.00748, -7.05515, 2.58206),
    10: (0.0, -0.02492, -0.40123, 1.45599, -2.27052, 1.82566, -0.62743),
    11: (-0.76253, 0.49069, -0.93055, 1.43682, -1.49741, 1.00358, -0.27971),
    12: (-7.31604, -0.22392, 0.04486, 0.00939, -0.0025, 0.0, 0.0),
    13: (-3.92497, -0.21088, 0.12101, -0.05773, 0.01777, -0.00312, 0.00024),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.64189, 0.2, 1.5441),  # 1
    (0.61065, 0.546, None),
    (1.87426, 0.5611, 1.5441),
    (-4.89243, 0.02, None),
    (0.0, 0.04404, None),  # 5
    (-28.90314, 0.40037, 1.5441),
    (-1.20836, 0.07496, None),
    (8.74404, 0.2, 1.65041),
    (1.68274, 0.2196, None),
    (-16.69326, 0.70659, 1.5441),  # 10
    (-0.7583, 0.03, None),
    (0.90135, 0.24, 1.63916),
    (0.52299, 0.4, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.71734, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))

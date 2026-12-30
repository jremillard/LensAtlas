"""Zoom lens, 15 elements, 14.74 to 78.21 mm, f/2.87 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.74  # no value depends on it

POSITIONS = {  # d5, d14, d19, d22, d24, d28
    1: (1.0, 29.974, 7.455, 3.896, 5.05, 5.0),
    2: (15.734, 8.438, 6.598, 3.955, 6.514, 17.557),
    3: (50.015, 1.0, 9.852, 1.5, 7.518, 30.785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.492e-05, -2.805e-08, 4.172e-11, -3.731e-14),
    15: (0.0, -2.686e-05, -4.953e-08, 2.916e-10, -8.762e-13),
    16: (0.0, 1.538e-05, -2.549e-08, 2.661e-10, 0.0),
    23: (0.0, 7.124e-05, -2.204e-07, 1.241e-09, 4.679e-13),
    27: (0.0, -9.611e-05, 5.149e-07, -2.641e-09, 6.244e-12),
}  # fmt: skip


def rows(d5, d14, d19, d22, d24, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (500.0, 1.8, 1.8467),  # 1
        (101.447, 5.091, 1.7725),
        (1900.437, 0.2, None),
        (75.849, 4.843, 1.835),
        (236.882, d5, None),  # 5
        (688.988, 0.2, 1.5273),
        (125.517, 1.6, 1.835),
        (16.547, 8.068, None),
        (-75.218, 1.1, 1.835),
        (35.72, 1.206, None),  # 10
        (37.867, 4.619, 1.8467),
        (-62.091, 1.282, None),
        (-38.0, 1.1, 1.835),
        (-60.969, d14, None),
        (17.363, 4.662, 1.5831),  # 15
        (-44.488, 2.5, None),
        (0.0, 3.0, None),
        (29.129, 1.2, 1.9229),
        (15.23, d19, None),
        (24.413, 5.336, 1.497),  # 20
        (-13.54, 0.9, 1.834),
        (-21.8, d22, None),
        (-34.509, 2.0, 1.8061),
        (-44.727, d24, None),
        (-13.904, 1.0, 1.834),  # 25
        (-128.527, 0.1, None),
        (23.31, 3.031, 1.8467),
        (-1000.0, d28, None),
        (0.0, 2.82, 1.5168),
        (0.0, 1.0, None),  # 30
        (0.0, 0.5, 1.5567),
        (0.0, 1.0, None),  # 32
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

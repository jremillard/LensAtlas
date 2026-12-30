"""Zoom lens, 12 elements, 1 to 18.777 mm, f/2.87 to 4.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d12, d17, d19, d22, d24
    1: (0.14, 6.451, 1.556, 0.429, 1.908, 1.726, 0.21957),
    2: (2.28, 3.66, 0.028, 2.143, 1.096, 2.538, 0.218569),
    3: (5.451, 1.103, 0.858, 2.829, 0.47, 3.164, 0.216551),
    4: (7.602, 0.582, 0.515, 3.172, 1.951, 1.683, 0.211839),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.3727, -0.00813393, 0.000228368, -0.00126371, 0.00100851),
    20: (1.5265, -0.0107877, 0.00208699, -0.00234305, 0.000675184),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (11.555, 0.317, 1.90366),  # 1
        (6.692, 0.933, 1.497),
        (-786.073, 0.037, None),
        (6.578, 0.528, 1.603),
        (28.615, d5, None),  # 5
        (8.394, 0.131, 1.755),
        (1.493, 0.961, None),
        (-5.924, 0.112, 1.7725),
        (4.435, 0.088, None),
        (3.04, 0.392, 1.92286),  # 10
        (10.735, d11, None),
        (0.0, d12, None),
        (2.656, 0.746, 1.618),
        (-6.005, 0.071, None),
        (2.325, 0.339, 1.603),  # 15
        (8.89, 0.112, 1.8061),
        (1.735, d17, None),
        (-4.663, 0.112, 1.8061),
        (-6.843, d19, None),
        (3.582, 0.519, 1.58913),  # 20
        (-3.41, 0.103, 1.92286),
        (-4.897, d22, None),
        (0.0, 0.267, 1.5168),
        (0.0, d24, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))

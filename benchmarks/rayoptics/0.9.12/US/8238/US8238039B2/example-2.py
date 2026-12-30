"""Zoom lens, 18 elements, 18.5 to 131 mm, f/3.47 to 5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d25, d32
    1: (2.07, 27.416, 6.418, 37.991633),
    2: (33.852, 7.23, 2.049, 69.909782),
    3: (48.965, 1.8, 1.45, 81.333343),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.8002e-05, -3.7559e-08, 6.8267e-11, 8.7996e-14),
    21: (8.7304, 3.1486e-05, 5.1049e-08, 8.6475e-10, 0.0),
    26: (-1.2727, -3.4833e-05, 2.5329e-08, -1.861e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (127.1007, 2.0, 1.84666),  # 1
        (68.0866, 7.4621, 1.48749),
        (-789.7221, 0.1, None),
        (58.51, 5.7779, 1.658441),
        (205.2524, d5, None),  # 5
        (155.8421, 0.15, 1.55389),
        (91.9644, 1.2, 1.834807),
        (14.4078, 6.8486, None),
        (-33.7631, 1.0, 1.816),
        (52.331, 0.1, None),  # 10
        (35.0, 4.0788, 1.84666),
        (-35.3134, 1.1463, None),
        (-20.8608, 1.0, 1.788),
        (-46.1994, d14, None),
        (0.0, 0.5, None),  # 15
        (33.3603, 2.9346, 1.516798),
        (-42.6922, 0.1, None),
        (24.9127, 3.376, 1.497),
        (-38.2884, 1.0, 1.85026),
        (573.084, 3.0, None),  # 20
        (-37.4522, 0.1, 1.55389),
        (-37.6846, 1.0, 1.5168),
        (31.212, 1.6802, 1.755199),
        (50.0206, 1.5, None),
        (0.0, d25, None),  # 25
        (64.5178, 3.2899, 1.51612),
        (-35.6588, 0.5, None),
        (500.0, 2.0396, 1.48749),
        (-78.8097, 1.3, 1.85026),
        (50.861, 0.8683, None),  # 30
        (140.0573, 3.6434, 1.48749),
        (-29.2586, d32, None),  # 32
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

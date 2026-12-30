"""Zoom lens, 17 elements, 36 to 102 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d29
    1: (2.8132, 17.0438, 9.2204, 37.99783),
    2: (14.8108, 9.1976, 5.0689, 46.884483),
    3: (25.7954, 1.986, 1.296, 54.181336),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (18.3962, 3.3398e-06, -1.9602e-10, -7.8904e-12, 1.3752e-13),
    28: (-8.6563, -1.995e-06, 5.1139e-09, -3.0096e-11, 6.8708e-14),
}  # fmt: skip


def rows(d5, d14, d20, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (144.113, 2.5, 1.84666),  # 1
        (67.826, 10.5, 1.64),
        (-364.797, 0.1, None),
        (40.616, 6.0, 1.64),
        (75.574, d5, None),  # 5
        (82.175, 1.5, 1.713),
        (24.525, 6.75, None),
        (-32.141, 1.6, 1.84042),
        (20.629, 3.0, 1.64831),
        (45.237, 0.5, None),  # 10
        (43.655, 6.3, 1.80458),
        (-23.037, 0.3, None),
        (-21.985, 1.5, 1.90265),
        (-143.16, d14, None),
        (64.067, 10.0, 1.5168),  # 15
        (-19.537, 1.6, 1.79631),
        (-88.675, 0.1, None),
        (51.289, 7.0, 1.5168),
        (-53.235, 1.6, 1.80384),
        (-110.016, d20, None),  # 20
        (160.677, 11.0, 1.713),
        (-24.301, 1.8, 1.79631),
        (-49.907, 0.5, None),
        (32.995, 7.0, 1.64),
        (-373.76, 5.45, None),  # 25
        (-49.791, 1.8, 1.84042),
        (34.181, 6.1, None),
        (62.042, 3.6, 1.62041),
        (-1435.177, d29, None),  # 29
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

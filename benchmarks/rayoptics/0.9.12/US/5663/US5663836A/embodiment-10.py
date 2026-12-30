"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (32.29, 27.999258),
    2: (14.188, 39.373542),
    3: (2.771, 57.308597),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.3711, 2.7458e-07, 8.9015e-09, -7.1846e-11),
    6: (0.0, -4.4084e-06, -4.3704e-08, 7.5813e-10),
    9: (-0.0018, -0.00015417, -8.6017e-07, -2.1284e-08),
    12: (0.0, -1.8827e-05, -1.3806e-07, 2.1554e-10),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (102.038, 1.8, 1.8061),  # 1
        (15.451, 5.51, None),
        (22.995, 4.1, 1.80518),
        (45.524, d4, None),
        (0.0, 1.0, None),  # 5
        (12.575, 5.5, 1.58313),
        (-23.968, 1.5, 1.74077),
        (0.0, 7.57, None),
        (-56.836, 1.8, 1.72916),
        (635.461, 4.56, None),  # 10
        (-41.402, 1.8, 1.6968),
        (-56.311, d12, None),  # 12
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

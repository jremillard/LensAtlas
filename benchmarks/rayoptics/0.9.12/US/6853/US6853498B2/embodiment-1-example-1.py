"""Zoom lens for a digital camera, 4.85-14.56 mm, embodiment 1, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (17.0, 4.2, 2.59, 0.8),
    2: (6.2, 9.21, 2.1, 0.8),
    3: (2.5, 13.82, 1.9, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (9.929459, -4.76551e-05, -1.71517e-05, 1.52764e-06, -5.03541e-08),
    4: (0.0, -0.000302111, -1.60862e-05, 1.35042e-06, -4.78513e-08),
    8: (1.034274, -0.000377288, 1.30637e-05, -6.1098e-08, -1.86447e-07),
    9: (26.83951, 0.00113742, 7.11799e-07, 1.85091e-05, -4.17753e-06),
    10: (-0.362413, -0.000142794, 1.95844e-05, 3.84404e-05, -1.94193e-06),
    11: (-4.8569, -0.00444994, 0.000358815, -2.46853e-06, 1.67076e-07),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-38.789, 0.8, 1.63135),  # 1
        (5.449, 1.56, None),
        (16.102, 1.82, 1.684),
        (0.0, d4, None),
        (0.0, 0.8, None),  # 5
        (4.69, 3.3, 1.61369),
        (-7.711, 0.1, None),
        (-8.291, 1.25, 1.684),
        (13.609, d9, None),
        (-5.897, 1.43, 1.58303),  # 10
        (-4.579, d11, None),
        (0.0, 1.13, 1.5168),
        (0.0, 1.0, None),
        (0.0, 0.5, 1.5168),
        (0.0, d15, None),  # 15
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

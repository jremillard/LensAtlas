"""Zoom lens, 7 elements, 4.75 to 16.43 mm, f/2.78 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (16.77, 2.7, 4.97),
    2: (7.1, 8.24, 4.43),
    3: (2.17, 17.94, 2.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.7802, 5.551e-05, 1.727e-07, -1.998e-07, 6.955e-09, 0.0),
    4: (0.0, -4.846e-05, 3.42e-06, 4.006e-08, -4.178e-09, 0.0),
    6: (0.0, -0.0006412, -4.796e-05, 6.036e-06, -6.47e-07, 0.0),
    13: (0.0, 0.0007442, -9.347e-05, 9.894e-06, -5.255e-07, 1.088e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (96.707, 1.1, 1.878),  # 1
        (5.757, 1.219, None),
        (9.382, 1.778, 1.996),
        (22.204, d4, None),
        (0.0, 0.3, None),  # 5
        (4.225, 1.5, 1.805),
        (-50.0, 0.6, 1.717),
        (3.642, 0.6, None),
        (15.017, 0.6, 1.62),
        (5.586, 1.5, 1.589),  # 10
        (-16.364, d11, None),
        (100.0, 1.1, 1.665),
        (-15.52, d13, None),
        (0.0, 0.9, 1.517),
        (0.0, 0.87, None),  # 15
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

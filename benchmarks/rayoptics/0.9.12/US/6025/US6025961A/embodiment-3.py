"""Zoom lens for a digital camera, 4 elements, 3.3 to 9.4 mm, f/2.03 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (13.73, 0.8, 2.309),
    2: (5.359, 2.54, 2.3089),
    3: (0.4, 5.481, 2.3093),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.0016304, -6.9685e-05, 1.7269e-06, 0.0, 0.0),
    3: (0.0, -0.0010366, 7.2273e-05, -6.3612e-06, 1.1953e-06, -5.3481e-08),
    4: (0.0, -0.0012695, 5.7868e-05, -1.3107e-05, 2.2643e-06, -1.4283e-07),
    6: (0.0, -0.0010435, -0.00014792, 1.4927e-05, -2.8654e-06, 0.0),
    8: (0.0, -0.0027963, -0.00046537, 0.00019649, -3.4003e-05, 2.4924e-06),
    9: (0.0, 0.00055843, -0.0011082, 0.00061307, -0.00013271, 1.1115e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (52.424, 0.4, 1.6228),  # 1
        (3.727, 1.82, None),
        (9.469, 3.022, 1.84666),
        (17.105, d4, None),
        (0.0, 0.4, None),  # 5
        (4.25, 4.512, 1.48749),
        (-4.499, 0.156, None),
        (-9.278, 2.361, 1.84666),
        (-37.289, d9, None),
        (0.0, 4.2, 1.54426),  # 10
        (0.0, d11, None),  # 11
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

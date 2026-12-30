"""Zoom lens, 11 elements, 6.5 to 61 mm, f/3.5 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (0.9, 15.13311, 5.66087, 6.59264, 4.209879),
    2: (10.93565, 5.09746, 2.06239, 10.19112, 4.210085),
    3: (13.96348, 2.06963, 8.7039, 3.54961, 4.210186),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.5496, 6.129e-06, 4.7568e-09, 0.0),
    7: (-0.7504, 0.00036388, 7.0012e-06, -1.3653e-08),
    13: (-0.8329, 0.00015414, 2.2849e-05, -9.8908e-07),
    22: (0.0, -0.00011666, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (25.9678, 1.4, 1.94595),  # 1
        (21.021, 6.1, 1.49782),
        (339.322, 0.1, None),
        (17.2833, 4.7, 1.49782),
        (132.3282, d5, None),  # 5
        (-1236.7392, 1.0, 1.85049),
        (5.0328, 2.2, None),
        (-38.8019, 1.0, 1.883),
        (11.0291, 0.9, None),
        (11.6547, 1.6, 1.94595),  # 10
        (96.0997, d11, None),
        (0.0, 0.5, None),
        (4.8302, 1.8, 1.48749),
        (11.7906, 0.1, None),
        (9.025, 1.0, 1.83481),  # 15
        (5.3685, 0.8, None),
        (-83.9696, 1.7, 1.49782),
        (-10.6798, 0.0, None),
        (0.0, d19, None),
        (9.844, 1.0, 2.00069),  # 20
        (6.478, 3.5, 1.49782),
        (-21.765, d22, None),
        (0.0, 1.6, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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

"""Zoom lens, 7 elements, 8.9 to 26.7 mm, f/2.803 to 4.352. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d20
    1: (1.686, 17.393, 14.398, 5.422, 14.789, 2.00047),
    2: (11.413, 7.667, 8.43, 7.135, 19.045, 1.999626),
    3: (17.062, 2.0, 2.0, 6.302, 26.325, 2.000051),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.5737e-06, 3.4236e-09, 3.3566e-12, -2.4726e-14),
    10: (0.0, -0.00012078, -9.4584e-07, 8.7354e-09, -1.7356e-10),
    14: (0.0, -4.3466e-05, -1.1251e-07, 3.8242e-09, -3.8018e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (57.4208, 6.0, 1.49241),  # 1
        (-123.0099, d2, None),
        (69.5577, 1.6, 1.6968),
        (14.2834, 6.2586, None),
        (-21.175, 2.0, 1.49241),  # 5
        (21.5395, 4.0013, None),
        (27.4483, 2.0, 1.84666),
        (61.9967, d8, None),
        (0.0, d9, None),
        (10.1242, 6.4751, 1.49241),  # 10
        (-33.1255, 0.15, None),
        (37.2082, 1.0, 1.84666),
        (11.0517, d13, None),
        (19.5986, 4.5, 1.49241),
        (-24.6901, d15, None),  # 15
        (0.0, 1.14, 1.54771),
        (0.0, 0.81, 1.54771),
        (0.0, 1.0, None),
        (0.0, 1.6, 1.514),
        (0.0, d20, None),  # 20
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

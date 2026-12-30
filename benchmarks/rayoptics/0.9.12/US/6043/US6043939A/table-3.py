"""Zoom lens, 9 elements, 23.81 to 87.4 mm, f/5.7 to 9.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (3.0, 8.91, 4.832538),
    2: (11.94, 1.75, 52.987845),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0055163, -7.40082e-05, -1.82828e-07, -3.529491e-09, -2.186553e-11),
    15: (-0.2693753, 5.001755e-05, 3.144153e-07, 6.444481e-09, 4.768616e-11),
    16: (-1.4029744, 3.190526e-05, 7.977442e-08, -5.269055e-09, -1.078765e-10),
    17: (0.297336, -3.196388e-05, -2.699297e-07, -9.708231e-10, -3.817359e-11),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (36.641, 4.48, 1.56006),  # 1
        (-51.728, 1.1, None),
        (-28.101, 1.0, 1.83237),
        (71.701, 0.1, None),
        (9.63, 1.0, 1.49078),  # 5
        (16.536, d6, None),
        (0.0, 1.31, None),
        (-7.321, 1.0, 1.51117),
        (-10.713, 0.1, None),
        (15.692, 2.27, 1.48749),  # 10
        (-16.38, 0.56, None),
        (-650.774, 1.0, 1.834),
        (28.169, 0.5, None),
        (102.17, 1.77, 1.77554),
        (-17.915, d15, None),  # 15
        (-9.277, 1.0, 1.49023),
        (-14.553, 0.1, None),
        (-12.882, 1.0, 1.6184),
        (205.326, d19, None),  # 19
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
print(json.dumps(out))

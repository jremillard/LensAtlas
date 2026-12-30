"""Zoom lens, 5 elements, 28.57 to 58.23 mm, f/4.65 to 9.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (7.93465, 7.969694),
    2: (4.28474, 19.820842),
    3: (1.8, 36.262939),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00034446, -7.7971e-06, -5.1405e-08, 3.8317e-12),
    4: (0.0, 3.476e-05, -5.5561e-06, 1.5844e-07, 1.7468e-11),
    8: (0.0, 0.00014524, 3.788e-06, -1.5476e-07, 2.0038e-10),
    9: (0.0, -2.7151e-05, 2.9751e-06, -1.4428e-07, -6.5743e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-190.8897, 1.0, 1.84666),  # 1
        (63.1487, 0.3, None),
        (17.9869, 1.5, 1.58423),
        (17.1695, 3.3271, None),
        (59.9109, 2.8, 1.51633),  # 5
        (-8.8811, 0.8, None),
        (0.0, d7, None),
        (-21.6604, 1.7622, 1.49241),
        (-18.232, 5.0452, None),
        (-7.6377, 1.2, 1.72916),  # 10
        (-21.9051, d11, None),  # 11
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

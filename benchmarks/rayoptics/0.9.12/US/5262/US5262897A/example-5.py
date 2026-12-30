"""Zoom lens, 10 elements, 28.7 to 82 mm, f/3.5 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d19
    1: (33.069, 0.992, 10.88848),
    2: (12.971, 12.065, 10.87817),
    3: (1.035, 30.791, 10.89988),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.2356e-05, -3.7501e-08, -8.9879e-10),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (6650.4217, 1.804, 1.8061),  # 1
        (26.8309, 5.3654, None),
        (441.3474, 1.0, 1.8044),
        (51.6545, 0.8909, None),
        (34.8202, 5.9939, 1.72151),  # 5
        (-294.1355, d6, None),
        (17.2303, 5.0, 1.60729),
        (-46.7341, 1.5, 1.80518),
        (-121.526, 1.0, None),
        (0.0, 1.0, None),  # 10
        (19.3413, 4.9489, 1.51112),
        (-19.0795, 2.0, 1.8061),
        (20.5905, 4.1317, None),
        (-743.1396, 3.7, 1.59551),
        (-22.2865, 9.3684, None),  # 15
        (-11.4041, 1.0, 1.741),
        (-35.7289, d17, None),
        (-369.0335, 4.7523, 1.5725),
        (-48.4368, d19, None),  # 19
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

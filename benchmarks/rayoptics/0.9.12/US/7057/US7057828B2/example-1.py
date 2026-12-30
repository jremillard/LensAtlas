"""Zoom lens, 12 elements, 1 to 15.81 mm, f/1.87 to 3.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d24
    1: (0.12, 4.34, 1.84, 0.6, 0.7962549),
    2: (3.6, 0.86, 0.69, 1.75, 0.7993336),
    3: (4.26, 0.2, 2.24, 0.2, 0.8039784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (-3.46987, 0.00452418, -0.00116451, 0.00419744, -0.00548293, 0.00210828),
}  # fmt: skip


def rows(d5, d13, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (10.15, 0.28, 1.84666),  # 1
        (4.857, 1.16, 1.696797),
        (112.565, 0.04, None),
        (4.836, 0.65, 1.772499),
        (12.649, d5, None),  # 5
        (7.425, 0.14, 1.882997),
        (1.25, 0.72, None),
        (-4.043, 0.14, 1.882997),
        (17.697, 0.06, None),
        (2.258, 0.7, 1.84666),  # 10
        (-4.055, 0.05, None),
        (-2.965, 0.14, 1.785896),
        (3.65, d13, None),
        (3.37, 0.46, 1.74013),
        (-48.641, 0.34, None),  # 15
        (0.0, 0.46, None),
        (7.898, 0.14, 1.84666),
        (2.35, 0.65, 1.51633),
        (-5.433, d19, None),
        (3.4, 0.63, 1.696797),  # 20
        (-2.112, 0.14, 1.834),
        (-9.719, d22, None),
        (0.0, 0.65, 1.51633),
        (0.0, d24, None),  # 24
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

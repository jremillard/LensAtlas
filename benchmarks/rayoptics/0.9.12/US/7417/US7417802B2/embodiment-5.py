"""Zoom lens, 21 elements, 1 to 7.64 mm, f/1.66 to 2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.05  # no value depends on it

POSITIONS = {  # d14, d22, d29, d34, d40
    1: (0.29, 9.03, 1.81, 1.31, 0.159361),
    2: (7.11, 2.2, 1.18, 1.93, 0.166386),
    3: (8.41, 0.91, 2.07, 1.05, 0.163401),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.727547, -0.00174498, -4.15999e-05, 0.0),
    26: (-21.1922, 0.000497721, 2.2462e-05, -1.74512e-06),
}  # fmt: skip


def rows(d14, d22, d29, d34, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (60.588, 0.93, 1.712995),  # 1
        (9.071, 4.19, None),
        (1747.387, 0.76, 1.719995),
        (22.573, 1.48, None),
        (77.437, 1.78, 1.84666),  # 5
        (-25.177, 3.9, None),
        (18.577, 2.98, 1.603112),
        (-18.577, 0.25, None),
        (-205.801, 0.58, 1.84666),
        (10.137, 0.4, None),  # 10
        (13.449, 1.78, 1.48749),
        (-66.098, 0.06, None),
        (9.857, 1.58, 1.719995),
        (460.45, d14, None),
        (11.11, 0.29, 1.882997),  # 15
        (2.652, 1.05, None),
        (-25.71, 1.2, 1.808095),
        (-3.602, 0.5, 1.8596),
        (5.81, 0.5, None),
        (5.695, 1.14, 1.60342),  # 20
        (-5.695, 0.2, 1.882997),
        (-11.597, d22, None),
        (0.0, 1.06, None),
        (-6.017, 0.23, 1.638539),
        (4.38, 1.14, 1.68329),  # 25
        (-18.056, 1.84, None),
        (27.2, 1.61, 1.548141),
        (-4.307, 0.29, 2.0033),
        (-7.07, d29, None),
        (140.48, 0.73, 1.622992),  # 30
        (-11.298, 0.06, None),
        (11.963, 0.29, 1.84666),
        (6.1, 1.49, 1.48749),
        (-13.286, d34, None),
        (12.235, 0.85, 1.48749),  # 35
        (-8.964, 0.26, 1.647689),
        (-90.929, 1.75, None),
        (0.0, 5.84, 1.58913),
        (0.0, 1.1, 1.51633),
        (0.0, d40, None),  # 40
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

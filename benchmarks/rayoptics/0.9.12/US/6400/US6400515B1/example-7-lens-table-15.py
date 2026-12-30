"""Zoom lens, 11 elements, 6.7 to 25.9 mm, f/3.07 to 3.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.7, 8.116, 4.156, 2.202, 2.312851),
    2: (6.093, 2.723, 1.252, 5.106, 2.318936),
    3: (8.316, 0.5, 0.2, 6.158, 2.320113),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.00053164, -4.8611e-06, 3.858e-08),
    7: (0.0, 0.00052331, 1.0727e-05, 1.0211e-06),
    17: (0.0, -0.00035095, -2.2893e-05, 3.1631e-07),
    18: (0.0, 0.00081168, -6.6566e-06, 1.7258e-06),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (68.797, 1.1, 1.8335),  # 1
        (23.685, 3.04, 1.7545),
        (-295.13, 0.1, None),
        (14.636, 2.088, 1.7545),
        (36.561, d5, None),  # 5
        (331.726, 1.2, 1.7725),
        (6.964, 3.281, None),
        (-7.055, 0.7, 1.7725),
        (17.529, 1.305, 1.8335),
        (-20.01, d10, None),  # 10
        (0.0, 0.5, None),
        (17.211, 1.748, 1.64939),
        (-8.162, 0.5, 1.84666),
        (-26.221, d14, None),
        (6.566, 2.884, 1.59898),  # 15
        (-51.162, 1.371, None),
        (56.257, 1.2, 1.84666),
        (8.477, 2.119, None),
        (11.481, 1.866, 1.48749),
        (-130.207, d20, None),  # 20
        (0.0, 3.4, 1.5168),
        (0.0, d22, None),  # 22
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

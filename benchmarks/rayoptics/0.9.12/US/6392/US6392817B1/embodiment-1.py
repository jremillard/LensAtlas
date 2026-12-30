"""Zoom lens, 10 elements, 1 to 2.83 mm, f/2.88 to 2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d22
    1: (0.14, 1.09, 0.56, 0.81, 0.416003),
    2: (0.68, 0.56, 0.38, 0.99, 0.414154),
    3: (1.03, 0.2, 0.38, 0.99, 0.423957),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-17.8442, -0.0181708, 0.088996, -2.48568, 24.0532, -45.1092),
    18: (-3.20254, 0.0149323, 0.0399194, -0.127077, -0.0750519, 0.938343),
}  # fmt: skip


def rows(d5, d10, d13, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (4.676, 0.16, 1.84666),  # 1
        (2.483, 0.85, 1.48749),
        (-19.772, 0.03, None),
        (2.066, 0.52, 1.772499),
        (7.758, d5, None),  # 5
        (48.727, 0.09, 1.882997),
        (0.678, 0.32, None),
        (-2.975, 0.08, 1.517417),
        (0.763, 0.37, 1.84666),
        (3.243, d10, None),  # 10
        (1.712, 0.23, 1.58313),
        (-2.689, 0.14, None),
        (0.0, d13, None),
        (-2.949, 0.08, 1.84666),
        (1.574, 0.32, 1.712995),  # 15
        (-3.564, 0.02, None),
        (2.936, 0.29, 1.6935),
        (-2.06, d18, None),
        (0.0, 0.19, 1.5168),
        (0.0, 0.2, 1.55232),  # 20
        (0.0, 0.12, 1.55671),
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

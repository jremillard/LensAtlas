"""Headset eyepiece, 4 elements, 25.68 to 24.47 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d20
    1: (4.894, 1.47),
    2: (0.313, 6.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -7.5329e-05, 1.0051e-06, -1.0763e-08, 7.5462e-11, -3.1805e-13, 7.3497e-16, -6.9463e-19),
    3: (0.0, -8.0259e-05, 5.4774e-07, -3.1739e-09, 8.1268e-12, 1.9052e-14, -1.622e-16, 2.9328e-19),
    9: (0.0, -1.8143e-05, 8.0901e-08, -1.5464e-10, 1.0871e-13, 0.0, 0.0, 0.0),
    10: (-28.052, -1.6694e-06, 3.5104e-09, -1.345e-11, 4.179e-14, -1.1662e-16, 1.7532e-19, -1.0049e-22),
    11: (0.0, -1.8143e-05, 8.0901e-08, -1.5464e-10, 1.0871e-13, 0.0, 0.0, 0.0),
    19: (0.0, -1.8143e-05, 8.0901e-08, -1.5464e-10, 1.0871e-13, 0.0, 0.0, 0.0),
    20: (-28.052, -1.6694e-06, 3.5104e-09, -1.345e-11, 4.179e-14, -1.1662e-16, 1.7532e-19, -1.0049e-22),
}  # fmt: skip


def rows(d3, d20):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 12.0, None),  # 1
        (72.364, 5.435, 1.545),
        (-109.387, d3, None),
        (0.0, 0.1, 1.533),
        (0.0, 0.1, 1.533),  # 5
        (0.0, 0.1, 1.533),
        (0.0, 1.87, 1.657),
        (200.0, 8.171, 1.545),
        (-86.218, 1.88, 1.657),
        (-95.645, -1.88, "mirror"),  # 10
        (-86.218, -8.171, 1.545),
        (200.0, -1.87, 1.657),
        (0.0, -0.1, 1.533),
        (0.0, -0.1, 1.533),
        (0.0, 0.1, "mirror"),  # 15
        (0.0, 0.1, 1.533),
        (0.0, 1.87, 1.657),
        (200.0, 8.171, 1.545),
        (-86.218, 1.88, 1.657),
        (-95.645, d20, None),  # 20
        (0.0, 0.1, 1.533),  # 21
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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

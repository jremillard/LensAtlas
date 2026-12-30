"""Zoom lens, 12 elements, 3.6 to 71.2 mm, f/1.85 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d13, d15, d19, d22
    1: (0.38, 17.79, 1.89, 8.86, 4.11),
    2: (5.6, 8.63, 3.22, 5.18, 7.79),
    3: (17.89, 1.0, 1.26, 11.82, 1.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (1.78298, -0.000200006, 6.16221e-06, -8.4848e-07, 4.96148e-08, -1.03752e-09),
}  # fmt: skip


def rows(d5, d13, d15, d19, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (49.643, 1.1, 1.84666),  # 1
        (20.293, 4.25, 1.696797),
        (-282.663, 0.2, None),
        (18.571, 2.64, 1.804),
        (41.963, d5, None),  # 5
        (27.302, 0.6, 1.882997),
        (4.164, 2.45, None),
        (-16.016, 0.6, 1.882997),
        (19.33, 0.5, None),
        (9.019, 1.64, 1.92286),  # 10
        (95.084, 0.57, None),
        (14.985, 0.6, 1.834),
        (10.483, d13, None),
        (17.404, 2.24, 1.583126),
        (-23.178, d15, None),  # 15
        (0.0, 2.13, None),
        (-891.975, 0.6, 1.84666),
        (14.695, 2.18, 1.517417),
        (-15.927, d19, None),
        (14.659, 2.63, 1.622992),  # 20
        (-7.342, 0.6, 1.8061),
        (-17.649, d22, None),
        (0.0, 0.3, 1.544),
        (0.0, 1.2, 1.514),
        (0.0, 0.42, 1.544),  # 25
        (0.0, 0.7, None),
        (0.0, 0.7, 1.5),
        (0.0, 1.19, None),  # 28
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

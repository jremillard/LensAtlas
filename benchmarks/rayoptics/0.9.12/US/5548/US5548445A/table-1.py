"""Zoom lens for a video camera, 11 elements, 3.5 to 40.69 mm, f/1.81 to 1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.338, 17.663, 5.462, 0.103, 3.630947),
    2: (11.588, 6.413, 0.658, 4.906, 3.540093),
    3: (16.338, 1.663, 4.057, 1.507, 2.799888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.7674274, 5.7276796e-05, -2.6450717e-07, 5.86211e-09, 3.1308519e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (33.2254, 0.915, 1.84666),  # 1
        (19.7125, 5.524, 1.63854),
        (-421.9114, 0.0675, None),
        (20.7, 2.3537, 1.63854),
        (59.6572, d5, None),  # 5
        (74.0044, 0.615, 1.72),
        (5.8566, 2.4975, None),
        (-9.5886, 0.5925, 1.72),
        (6.75, 1.6575, 1.80518),
        (965.4929, d10, None),  # 10
        (0.0, 1.4325, None),
        (16.7048, 3.0, 1.58913),
        (-9.1967, 0.3825, None),
        (-7.6293, 1.0125, 1.84666),
        (-12.6911, d15, None),  # 15
        (38.3474, 1.7175, 1.62041),
        (-21.1077, d17, None),
        (10.6083, 0.8025, 1.80518),
        (6.5606, 0.6075, None),
        (10.8495, 2.415, 1.51633),  # 20
        (-19.9287, 1.0, None),
        (0.0, 5.0, 1.51633),
        (0.0, d23, None),  # 23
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

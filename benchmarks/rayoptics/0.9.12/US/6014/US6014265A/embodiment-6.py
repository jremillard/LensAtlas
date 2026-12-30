"""Zoom lens, 7 elements, 30.5 to 87 mm, f/4.48 to 10.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d5, d10, d13
    1: (1.132, 2.268, 12.496, 5.997),
    2: (8.191, 1.728, 5.976, 20.397),
    3: (14.285, 0.61, 1.0, 47.182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 7.87194e-05, -8.24497e-07, 3.55424e-08, -4.63116e-10),
    11: (0.79521, 8.41455e-05, -1.43845e-07, 4.10744e-09, -2.90057e-11),
}  # fmt: skip


def rows(d3, d5, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (15.733, 4.007, 1.4896),  # 1
        (42.487, 1.5, 1.84666),
        (32.035, d3, None),
        (38.65, 2.345, 1.84666),
        (97.253, d5, None),  # 5
        (-16.046, 2.729, 1.84666),
        (-54.905, 0.2, None),
        (0.0, 3.153, None),
        (60.542, 3.449, 1.75581),
        (-17.19, d10, None),  # 10
        (-20.641, 0.3, 1.52288),
        (-25.593, 1.5, 1.72916),
        (70.216, d13, None),  # 13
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

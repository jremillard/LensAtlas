"""Zoom lens, 7 elements, 11.2 to 27.499 mm, f/3.27 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.56  # no value depends on it

POSITIONS = {  # d6, d10, d15, d17
    1: (1.5949, 7.1424, 6.01695, 5.16455),
    2: (4.8161, 3.9212, 4.17129, 7.01043),
    3: (8.0373, 0.7, 1.87675, 9.3048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.34792, -0.0003390915, -2.210576e-05, -1.690132e-06, 9.416985e-09),
}  # fmt: skip


def rows(d6, d10, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (12.533, 1.2, 1.6779),  # 1
        (0.0, 2.8, 1.5168),
        (0.0, 2.8, 1.5168),
        (0.0, 0.1, None),
        (11.97, 0.5, 1.94594),  # 5
        (7.817, d6, None),
        (-8.699, 0.5, 1.6779),
        (6.437, 0.1, None),
        (6.818, 0.8, 1.94594),
        (11.409, d10, None),  # 10
        (0.0, 0.1, None),
        (5.276, 1.1, 1.6779),
        (-31.912, 0.1, None),
        (6.684, 0.4, 1.94594),
        (4.442, d15, None),  # 15
        (4.593, 3.271, 1.5312),
        (5.961, d17, None),
        (0.0, 0.21, 1.5168),
        (0.0, 0.1, None),  # 19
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

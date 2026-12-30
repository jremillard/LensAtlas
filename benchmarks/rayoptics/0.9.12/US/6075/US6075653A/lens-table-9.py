"""Projector zoom lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15, d17, d26
    1: (21.544, 4.129, 18.135, 4.089, 20.99166),
    2: (12.5, 16.081, 12.636, 6.681, 20.95013),
    3: (6.061, 28.769, 4.788, 8.28, 20.9612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 5.798e-06, 3.869e-09, 7.96e-12, -7.241e-15),
}  # fmt: skip


def rows(d6, d12, d15, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (97.974, 5.4, 1.74077),  # 1
        (-1205.363, 0.2, None),
        (132.74, 2.0, 1.48749),
        (35.027, 6.6, None),
        (-122.529, 2.0, 1.48749),  # 5
        (67.7, d6, None),
        (60.469, 4.5, 1.72916),
        (-178.267, 0.2, None),
        (42.235, 4.7, 1.72916),
        (-297.9, 2.0, 1.80518),  # 10
        (56.843, 1.7, None),
        (0.0, d12, None),
        (-113.024, 3.4, 1.84666),
        (-57.352, 2.0, 1.56883),
        (70.621, d15, None),  # 15
        (-56.844, 2.9, 1.60311),
        (-45.69, d17, None),
        (-30.079, 2.0, 1.84666),
        (-80.276, 10.6, 1.62041),
        (-29.139, 0.2, None),  # 20
        (82.371, 11.7, 1.62041),
        (-105.422, 0.2, None),
        (84.147, 3.3, 1.80518),
        (96.57, 0.0, None),
        (0.0, 44.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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

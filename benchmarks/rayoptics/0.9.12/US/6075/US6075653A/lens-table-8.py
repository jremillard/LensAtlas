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
    1: (13.385, 5.196, 19.985, 3.105, 17.453),
    2: (6.889, 9.425, 16.111, 9.247, 17.52596),
    3: (2.4, 15.039, 11.693, 12.539, 17.55995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 3.571e-06, 3.179e-09, 6.193e-12, -6.492e-15),
}  # fmt: skip


def rows(d6, d12, d15, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (636.0449, 4.9, 1.74077),  # 1
        (-100.693, 0.2, None),
        (231.901, 2.0, 1.48749),
        (27.025, 11.1, None),
        (-27.333, 2.0, 1.48749),  # 5
        (-402.134, d6, None),
        (108.628, 5.4, 1.72916),
        (-66.366, 0.2, None),
        (52.332, 8.9, 1.72916),
        (-29.9, 2.0, 1.80518),  # 10
        (-105.002, 0.2, None),
        (0.0, d12, None),
        (-50.685, 4.1, 1.84666),
        (-27.855, 2.0, 1.56883),
        (51.769, d15, None),  # 15
        (-362.738, 4.5, 1.60311),
        (-50.636, d17, None),
        (-33.48557, 2.0, 1.84666),
        (49.881, 9.1, 1.62041),
        (-88.841, 0.4, None),  # 20
        (-616.017, 5.9, 1.62041),
        (-76.275, 0.2, None),
        (174.825, 10.5, 1.80518),
        (-63.172, 0.0, None),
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

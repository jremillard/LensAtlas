"""Zoom lens, 7 elements, 5.3 to 15 mm, f/3.49 to 6.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.26  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (18.04385, 3.80248, 2.931928),
    2: (9.59417, 7.99328, 2.931998),
    3: (4.52069, 15.10342, 2.932146),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.000509778, 4.10054e-05, -2.66028e-06, 5.65286e-08),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (45.9976, 2.5, 1.80518),  # 1
        (-25.3399, 0.8, 1.66672),
        (7.6532, d3, None),
        (0.0, 1.6, None),
        (17.6342, 1.0, 1.804),  # 5
        (-24.2545, 0.1, None),
        (5.8985, 2.0, 1.804),
        (58.1685, 0.75, 1.80518),
        (4.2769, d9, None),
        (10.6164, 2.0, 1.58313),  # 10
        (-32.4581, 0.3, None),
        (0.0, 2.17, 1.5168),
        (0.0, d13, None),  # 13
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

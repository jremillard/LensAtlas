"""Zoom lens, 5 elements, 6.12 to 17.81 mm, f/2.94 to 5.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d7, d9
    1: (10.45, 1.13, 7.8),
    2: (4.05, 1.75, 12.22),
    3: (1.36, 2.1, 17.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-80.0145, -0.000562171, 5.99271e-05, -9.36504e-07, -1.43218e-08),
    3: (-0.293576, 0.000995239, -0.00011384, 1.65856e-05, -5.79134e-07),
    4: (-0.645618, -0.00157415, -8.00231e-05, -8.59288e-06, 4.87138e-07),
    7: (-0.532882, 0.00361062, -1.82861e-05, -8.7946e-05, -2.59034e-06),
    8: (0.0, 0.00559331, 0.000201694, 9.70049e-06, -1.53705e-06),
    9: (-13.9092, 0.00246004, 0.000228122, 3.36471e-05, 0.0),
}  # fmt: skip


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-16.399, 0.6, 1.48749),  # 1
        (4.638, 0.4, 1.62524),
        (6.398, d3, None),
        (4.121, 2.39, 1.58313),
        (-10.859, 0.25, None),  # 5
        (9.835, 0.56, 1.7552),
        (2.985, d7, None),
        (15.879, 1.35, 1.71999),
        (-14.398, d9, None),
        (0.0, 1.0, 1.51633),  # 10
        (0.0, 0.45, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

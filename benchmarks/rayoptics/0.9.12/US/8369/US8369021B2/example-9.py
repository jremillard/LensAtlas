"""Zoom lens, 8 elements, 10.25 to 27 mm, f/3.18 to 5.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (20.00031, 14.8367, 0.500047),
    2: (7.49502, 22.50971, 0.50023),
    3: (0.96317, 33.0669, 0.500616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6526, 3.4731e-05, 5.7359e-07, -4.0968e-09, 3.5914e-11),
    15: (-137.5884, -9.1968e-05, 8.9328e-06, -1.7455e-07, 1.9436e-09),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (39.4187, 1.0, 1.76802),  # 1
        (8.251, 5.99, None),
        (100.0, 1.0, 1.603),
        (26.7669, 1.7494, None),
        (18.6438, 2.0628, 1.84666),  # 5
        (38.9733, d6, None),
        (20.5516, 1.6053, 1.497),
        (-405.999, 1.0, None),
        (0.0, 1.0, None),
        (11.8321, 2.5, 1.755),  # 10
        (195.6077, 1.0545, 2.0033),
        (18.5805, 3.5589, None),
        (22.8835, 6.2633, 1.497),
        (-13.2799, 1.0, 1.883),
        (-41.6179, d15, None),  # 15
        (0.0, 3.07, 1.5168),
        (0.0, d17, None),  # 17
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

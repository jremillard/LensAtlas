"""Zoom lens, 12 elements, 11 to 22 mm, f/3.78 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.55  # no value depends on it

POSITIONS = {  # d6, d17, d19, d22
    1: (17.69, 3.66, 3.62, 11.27),
    2: (8.89, 3.02, 4.26, 17.83),
    3: (3.0, 1.3, 5.98, 28.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.54449, 6.5936e-06, 1.3705e-08, 8.5783e-11, 9.8148e-12),
    17: (0.0, 0.00015302, 1.329e-06, 4.4175e-09, 2.4817e-10),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (34.122, 1.6, 1.58313),  # 1
        (8.028, 9.42, None),
        (-71.877, 1.2, 1.7725),
        (17.965, 2.39, None),
        (22.361, 3.69, 1.8),  # 5
        (-196.84, d6, None),
        (-118.088, 1.92, 1.48749),
        (-27.338, 3.5, None),
        (0.0, 2.0, None),
        (13.335, 7.54, 1.48749),  # 10
        (-15.343, 0.8, 1.834),
        (26.144, 0.15, None),
        (11.701, 3.99, 1.497),
        (-17.985, 0.15, None),
        (-84.127, 5.08, 1.74077),  # 15
        (-8.398, 0.8, 1.854),
        (-59.178, d17, None),
        (146.634, 0.8, 1.834),
        (23.749, d19, None),
        (24.648, 5.3, 1.48749),  # 20
        (-29.395, 0.8, 1.834),
        (-199.614, d22, None),  # 22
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

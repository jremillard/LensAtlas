"""Zoom lens, 12 elements, 20.6 to 34 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d22
    1: (14.062, 8.363, 36.900497),
    2: (1.2, 1.4, 53.809086),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.379e-06, -2.702e-08, -5.875e-11),
}  # fmt: skip


def rows(d7, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (49.801, 1.5, 1.7725),  # 1
        (18.154, 7.124, None),
        (78.507, 1.5, 1.804),
        (22.601, 0.28, 1.53256),
        (18.0, 8.542, None),  # 5
        (35.566, 3.141, 1.84666),
        (85.56, d7, None),
        (55.294, 4.011, 1.51742),
        (-21.335, 1.5, 1.804),
        (-64.253, d10, None),  # 10
        (0.0, 1.612, None),
        (407.25, 2.868, 1.60323),
        (-29.307, 0.434, None),
        (25.32, 4.663, 1.48749),
        (-24.578, 1.5, 1.834),  # 15
        (120.988, 10.768, None),
        (59.183, 1.5, 1.84666),
        (24.867, 1.7, None),
        (-91.377, 2.579, 1.58913),
        (-25.913, 0.1, None),  # 20
        (-125.617, 2.112, 1.58913),
        (-47.568, d22, None),  # 22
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
print(json.dumps(out))

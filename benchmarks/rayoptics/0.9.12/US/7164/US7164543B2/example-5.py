"""Zoom lens, 11 elements, 5.944 to 16.834 mm, f/2.81 to 5.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d19, d27
    1: (13.74447, 1.02696, 3.97486, 0.591543),
    2: (6.49447, 6.56876, 5.68306, 0.580422),
    3: (0.99447, 0.95876, 16.79306, 0.561821),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-2.9459, -0.00015542, -2.1659e-06, 2.6492e-08),
    9: (-0.9755, 6.4179e-06, -9.147e-07, 4.9033e-08),
}  # fmt: skip


def rows(d7, d15, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (21.9689, 0.8, 1.883),  # 1
        (6.1015, 1.65, None),
        (0.0, 7.5, 1.883),
        (0.0, 0.3, None),
        (-25.0938, 0.8, 1.883),  # 5
        (42.396, 1.8, 1.82114),
        (-20.3866, d7, None),
        (0.0, 0.0, None),
        (7.5092, 2.0, 1.58913),
        (-25.9681, 0.2, None),  # 10
        (12.7999, 2.0, 1.497),
        (-12.7999, 1.5, 1.62004),
        (5.2389, 1.0, None),
        (25.684, 1.2, 1.6779),
        (417.9839, d15, None),  # 15
        (10.6526, 1.3, 1.497),
        (28.1536, 0.2, None),
        (7.9033, 1.2, 1.80518),
        (6.3799, d19, None),
        (9.8324, 0.8, 1.6485),  # 20
        (6.4986, 0.8, None),
        (14.858, 1.9, 1.58913),
        (-18.3676, 0.3, None),
        (0.0, 1.66, 1.54437),
        (0.0, 0.4418, None),  # 25
        (0.0, 0.5, 1.51633),
        (0.0, d27, None),  # 27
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

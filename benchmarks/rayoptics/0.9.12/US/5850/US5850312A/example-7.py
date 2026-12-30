"""Zoom lens, 6 elements, 39.1 to 86.7 mm, f/3.74 to 8.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (0.86, 15.57, 9.406009),
    2: (0.85, 7.81, 29.204569),
    3: (0.5, 2.86, 57.260238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.5291, -5.3535e-05, -3.6823e-07, 1.8007e-09, -3.922e-11),
    4: (0.0, 1.6946e-05, 4.4124e-07, -1.0783e-08, 1.1085e-10),
    11: (-1.3296, -3.9311e-05, -7.6313e-08, 1.1467e-09, -7.5329e-12),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (35.374, 2.0, 1.49241),  # 1
        (34.027, 3.19, None),
        (-24.873, 2.0, 1.49241),
        (-24.772, d4, None),
        (-146.704, 4.12, 1.80518),  # 5
        (51.193, 5.13, 1.6583),
        (-16.594, 1.0, None),
        (0.0, d8, None),
        (-44.43, 3.9, 1.62606),
        (-19.324, 4.0, None),  # 10
        (-13.162, 1.8, 1.6968),
        (342.768, d12, None),  # 12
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

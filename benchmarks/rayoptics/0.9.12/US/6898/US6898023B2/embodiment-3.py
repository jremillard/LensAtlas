"""Zoom lens, 6 elements, 3.35 to 6.44 mm, f/2.86 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d6, d15, d17
    1: (1.2, 5.7, 4.628, 1.0),
    2: (2.299, 2.281, 6.948, 1.0),
    3: (1.252, 1.035, 9.241, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.20787, -0.00169678, 7.620015e-05, -6.060053e-06, -6.619714e-07),
    8: (-1.0, -0.0006213306, 8.818258e-05, -5.543206e-06, -1.293282e-06),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-315.429, 1.25, 1.50914),  # 1
        (4.214, 1.7, None),
        (0.0, 4.8, 1.50914),
        (0.0, d4, None),
        (-7.52, 1.25, 1.50914),  # 5
        (-37.321, d6, None),
        (0.0, 0.0, None),
        (6.687, 2.1, 1.68893),
        (-11.062, 0.2, None),
        (6.81, 1.85, 1.5168),  # 10
        (-6.81, 0.0, None),
        (-6.81, 0.8, 1.80518),
        (4.416, 1.0, None),
        (10.599, 2.0, 1.50914),
        (-6.099, d15, None),  # 15
        (0.0, 1.2, 1.5168),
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

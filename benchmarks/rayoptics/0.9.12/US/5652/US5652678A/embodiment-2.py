"""Zoom lens, 9 elements, 28.8 to 68 mm, f/3.6 to 4.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16
    1: (42.961, 40.895525),
    2: (3.235, 71.335969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.869e-06, 4.974e-09, 1.8843e-11, 4.6657e-14),
    4: (0.0, 7.869e-06, 4.974e-09, 1.8843e-11, 4.6657e-14),
}  # fmt: skip


def rows(d7, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (170.105, 1.8, 1.77279),  # 1
        (22.643, 5.8, None),
        (66.081, 0.03, 1.49712),
        (66.081, 1.97, 1.50137),
        (28.484, 4.1, None),  # 5
        (34.056, 5.4, 1.68893),
        (167.762, d7, None),
        (38.648, 4.0, 1.48749),
        (-99.695, 0.1, None),
        (29.616, 3.1, 1.48749),  # 10
        (63.582, 0.1, None),
        (20.736, 5.5, 1.4645),
        (-86.892, 7.1, 1.80384),
        (16.37, 2.5, None),
        (167.074, 3.0, 1.56732),  # 15
        (-37.834, d16, None),  # 16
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

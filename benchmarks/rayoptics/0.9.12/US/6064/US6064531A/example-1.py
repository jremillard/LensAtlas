"""Zoom lens, 5 elements, 36.119 to 67.454 mm, f/4.66 to 7.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (3.27339, 10.8004, 11.859751),
    2: (12.01227, 2.0, 36.828501),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00013146, 1.6258e-06, -3.674e-08, 7.7579e-10),
    9: (0.0, 7.2761e-05, 4.7153e-07, -6.5433e-09, 3.4156e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (15.0519, 2.6, 1.72916),  # 1
        (42.9565, 1.6368, 1.84666),
        (22.1906, d3, None),
        (0.0, 3.5781, None),
        (-7.7012, 1.3226, 1.58144),  # 5
        (-12.4925, 0.1, None),
        (-618.1412, 3.5, 1.52542),
        (-9.4245, d8, None),
        (-14.119, 1.9, 1.52542),
        (-1435.7758, d10, None),  # 10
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

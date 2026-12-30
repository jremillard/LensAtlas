"""Zoom lens, 8 elements, 29 to 68 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d17
    1: (32.72, 0.99, 11.97, 36.94),
    2: (10.31, 6.32, 6.65, 49.56),
    3: (1.2, 11.44, 1.52, 61.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.20532e-05, 3.71259e-08, -1.13988e-10, 5.6041e-13),
    6: (0.0, -7.76686e-06, -7.61442e-09, -6.03861e-11, 1.17792e-13),
}  # fmt: skip


def rows(d5, d9, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (159.017, 1.3, 1.62041),  # 1
        (18.276, 6.05, None),
        (40.354, 0.2, 1.52249),
        (29.25, 3.59, 1.7552),
        (50.73, d5, None),  # 5
        (25.326, 0.1, 1.52249),
        (25.326, 5.58, 1.72916),
        (-37.891, 1.1, 1.84666),
        (-258.549, d9, None),
        (0.0, 4.24, None),  # 10
        (-148.524, 3.5, 1.76182),
        (-20.119, 1.1, 1.66446),
        (56.878, d13, None),
        (137.802, 3.59, 1.6968),
        (-29.004, 1.73, None),  # 15
        (-17.464, 1.1, 1.84666),
        (-25.628, d17, None),  # 17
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

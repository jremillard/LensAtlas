"""Zoom lens, 10 elements, 29 to 77 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18
    1: (38.13, 2.52, 14.35, 36.913429),
    2: (9.79, 9.71, 7.16, 51.884577),
    3: (1.53, 15.36, 1.51, 63.644531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 4.70896e-06, 1.54255e-08, -3.18991e-11, 2.89932e-14),
}  # fmt: skip


def rows(d5, d11, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (429.731, 1.5, 1.6968),  # 1
        (21.859, 0.2, 1.53256),
        (19.077, 4.0, None),
        (27.825, 3.76, 1.84666),
        (41.44, d5, None),  # 5
        (83.234, 2.44, 1.7725),
        (-61.352, 0.1, None),
        (19.315, 3.46, 1.48749),
        (-107.906, 1.1, 1.80518),
        (51.6, 1.52, None),  # 10
        (0.0, d11, None),
        (-61.697, 3.0, 1.84666),
        (-26.158, 1.1, 1.58144),
        (49.258, d14, None),
        (770.778, 3.67, 1.71299),  # 15
        (-26.066, 1.76, None),
        (-16.923, 1.1, 1.80518),
        (-23.852, d18, None),  # 18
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

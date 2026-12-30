"""Zoom lens, 9 elements, 39.3 to 111 mm, f/4 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (3.19, 13.84, 11.0),
    2: (9.18, 8.36, 24.86),
    3: (16.15, 2.58, 57.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 6.30085e-05, -5.16754e-08, 1.05593e-09, 0.0),
    13: (-1.0, 5.99608e-05, -1.51541e-07, 4.34336e-09, 1.521904e-11),
    14: (0.0, -1.50353e-05, -3.5387e-07, 2.53505e-09, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-36.926, 1.3, 1.84666),  # 1
        (-54.506, 0.1, None),
        (30.747, 3.2, 1.48749),
        (-71.646, d4, None),
        (-16.076, 1.4, 1.717),  # 5
        (17.974, 1.78, 1.80518),
        (43.772, 0.2, None),
        (21.515, 1.4, 1.69895),
        (10.605, 3.39, 1.6223),
        (-92.682, 0.2, None),  # 10
        (53.188, 2.93, 1.58913),
        (-17.646, d12, None),
        (-105.666, 3.0, 1.58547),
        (-26.048, 3.03, None),
        (-11.03, 1.5, 1.7725),  # 15
        (-155.697, d16, None),  # 16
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

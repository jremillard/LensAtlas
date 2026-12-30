"""Zoom lens, 4 elements, 40 to 60 mm, f/5.6 to 6.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (3.426, 9.174, 10.872309),
    2: (6.976, 5.624, 16.588444),
    3: (10.286, 2.314, 23.230528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.3106e-06, -1.3478e-09, -2.8637e-10, 0.0),
    7: (0.0, 5.6674e-05, -1.054e-07, -1.3935e-08, 2.6816e-10),
    9: (0.0, -8.4157e-05, 3.8696e-07, -1.3958e-09, 0.0),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (13.668, 1.0, 1.84666),  # 1
        (10.968, 0.5, None),
        (11.047, 3.8, 1.51728),
        (44.421, d4, None),
        (0.0, 6.3, None),  # 5
        (-56.904, 4.3, 1.72916),
        (-19.706, d7, None),
        (-12.253, 1.5, 1.617),
        (-73.96, d9, None),  # 9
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

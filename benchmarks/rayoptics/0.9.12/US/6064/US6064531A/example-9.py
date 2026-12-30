"""Zoom lens, 7 elements, 30.9 to 87.3 mm, f/4.73 to 12.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d13
    1: (2.5, 18.26, 5.954129),
    2: (17.418, 1.0, 72.037407),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.06032, 0.000141765, -2.34813e-06, 1.73134e-07, -4.13829e-09),
    11: (-0.86622, 1.77658e-05, -1.9692e-07, 0.0, 3.45778e-12),
}  # fmt: skip


def rows(d3, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (14.509, 3.131, 1.72825),  # 1
        (59.407, 1.5, 1.84666),
        (15.421, d3, None),
        (0.0, 1.282, None),
        (-9.164, 1.5, 1.8044),  # 5
        (-43.73, 0.25, None),
        (187.747, 2.432, 1.72916),
        (-17.17, 0.2, None),
        (54.599, 2.705, 1.48749),
        (-12.639, d10, None),  # 10
        (-44.826, 2.5, 1.72825),
        (-23.967, 1.5, 1.72916),
        (55.791, d13, None),  # 13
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

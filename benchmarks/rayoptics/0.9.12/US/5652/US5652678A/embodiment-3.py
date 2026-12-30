"""Zoom lens, 7 elements, 36.1 to 77.6 mm, f/3.76 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13
    1: (26.284, 46.833314),
    2: (0.992, 77.5841),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.296e-06, 1.423e-08, -1.732e-10, 7.189e-13),
}  # fmt: skip


def rows(d5, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (89.614, 1.6, 1.77279),  # 1
        (19.099, 0.07, 1.49712),
        (18.609, 7.6, None),
        (23.638, 2.5, 1.86074),
        (31.182, d5, None),  # 5
        (26.732, 3.25, 1.58913),
        (-90.747, 1.5, None),
        (19.302, 5.2, 1.5168),
        (157.069, 0.75, None),
        (-53.429, 3.4, 1.7552),  # 10
        (17.93, 2.1, None),
        (-357.871, 2.45, 1.68893),
        (-26.419, d13, None),  # 13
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

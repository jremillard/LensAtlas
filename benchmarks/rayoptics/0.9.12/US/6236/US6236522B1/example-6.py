"""Zoom lens, 5 elements, 39.124 to 87.234 mm, f/4.63 to 7.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (2.872, 16.151, 8.986322),
    2: (11.173, 7.942, 23.461725),
    3: (17.729, 1.2, 43.907271),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.2791, 6.7129e-05, 1.093e-06, -1.2672e-08, 1.6877e-10),
    9: (0.4982, 3.9791e-05, 6.2207e-07, -4.6373e-09, 1.891e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (19.8064, 3.2, 1.72916),  # 1
        (74.5403, 1.7, 1.84666),
        (33.0858, d3, None),
        (0.0, 4.5975, None),
        (-7.2916, 1.2486, 1.58144),  # 5
        (-8.4523, 0.1249, None),
        (-78.6267, 4.6873, 1.43875),
        (-12.2356, d8, None),
        (-16.8756, 1.8, 1.497),
        (379.8252, d10, None),  # 10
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

"""Zoom lens, 10 elements, 35.99 to 87.23 mm, f/3.69 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (8.76, 8.65, 12.9),
    2: (4.36, 5.26, 27.83),
    3: (0.6, 3.2, 49.18),
}

ASPHERES = {  # surface: K, A4, A6
    10: (3.24822, 3.64966e-05, 2.19988e-07),
    14: (8.74955, 7.09209e-05, 4.32173e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-49.649, 1.0, 1.7725),  # 1
        (164.447, 0.2, None),
        (29.342, 1.0, 1.8061),
        (15.55, 1.73, None),
        (18.512, 5.0, 1.71736),  # 5
        (42.005, d6, None),
        (26.65, 3.5, 1.6968),
        (826.088, 0.3, None),
        (27.985, 1.5, 1.492),
        (41.512, 1.0, None),  # 10
        (75.464, 1.97, 1.72825),
        (15.039, 6.69, 1.51633),
        (-20.141, d13, None),
        (-40.127, 1.5, 1.492),
        (-54.365, 1.0, None),  # 15
        (-308.138, 5.5, 1.76182),
        (-31.543, 3.4, None),
        (-11.965, 1.2, 1.7725),
        (-272.722, d19, None),  # 19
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

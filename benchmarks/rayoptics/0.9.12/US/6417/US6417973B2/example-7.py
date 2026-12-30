"""Zoom lens, 8 elements, 4.5 to 12.9 mm, f/2.684 to 4.489. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d8, d14, d16, d21
    1: (12.81554, 2.4746, 0.88665, 1.206199),
    2: (4.21755, 6.9624, 1.49525, 1.207209),
    3: (1.5, 12.52366, 1.37807, 1.207112),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.00036659, -4.1952e-05, -1.6473e-07),
    13: (0.0, -0.0004839, -1.3717e-07, 8.2327e-06),
}  # fmt: skip


def rows(d8, d14, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (23.0267, 2.3, 1.834),  # 1
        (61.6747, 0.4, None),
        (15.9771, 0.7, 1.8061),
        (5.5, 3.2, None),
        (-71.2824, 0.7, 1.7725),  # 5
        (10.6103, 0.5, None),
        (8.4732, 1.9, 1.84666),
        (19.1024, d8, None),
        (0.0, 1.2, None),
        (4.2893, 2.5, 1.8061),  # 10
        (0.0, 0.7, 1.7847),
        (3.2649, 0.8, None),
        (6.1863, 1.8, 1.6935),
        (-176.5384, d14, None),
        (15.9331, 2.0, 1.48749),  # 15
        (-27.9214, d16, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),  # 20
        (0.0, d21, None),  # 21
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

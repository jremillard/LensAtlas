"""Zoom lens, 13 elements, 18.4 to 27.3 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d6, d11, d14, d23
    1: (18.461, 4.326, 8.551, 42.382177),
    2: (5.351, 6.557, 6.816, 46.844812),
    3: (0.3, 7.846, 5.813, 49.422874),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.6396e-06, 3.1551e-09, -6.9514e-12, 1.4709e-14),
}  # fmt: skip


def rows(d6, d11, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (43.716, 2.0, 1.86994),  # 1
        (18.989, 14.0, None),
        (-86.359, 1.6, 1.84042),
        (75.253, 18.95, None),
        (95.685, 3.0, 1.69911),  # 5
        (735.641, d6, None),
        (24.693, 1.5, 1.90265),
        (16.576, 4.5, 1.4645),
        (-68.174, 0.1, None),
        (34.47, 2.75, 1.51454),  # 10
        (-139.738, d11, None),
        (-65.912, 2.2, 1.73038),
        (-16.57, 1.5, 1.7481),
        (36.691, d14, None),
        (22.288, 3.0, 1.49782),  # 15
        (81.627, 0.3, None),
        (33.611, 2.0, 1.80458),
        (20.491, 3.6, None),
        (-43.822, 3.5, 1.51454),
        (-20.698, 0.1, None),  # 20
        (77.825, 7.0, 1.49782),
        (-18.604, 1.5, 1.86074),
        (-38.417, d23, None),  # 23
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

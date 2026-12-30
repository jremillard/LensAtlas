"""Zoom lens, 12 elements, 24.696 to 101.857 mm, f/3.6 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d18, d21
    1: (54.1778, 2.5, 14.9439, 38.09011),
    2: (18.164, 7.3623, 8.3828, 55.79674),
    3: (2.0, 10.5888, 2.0, 100.0877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.748e-06, 1.037e-08, -1.861e-11, 3.579e-14),
    19: (0.0, -1.022e-05, -1.679e-08, 1.558e-11, -1.542e-13),
}  # fmt: skip


def rows(d5, d12, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (309.7833, 2.0, 1.835),  # 1
        (26.6425, 6.7487, None),
        (71.7975, 2.0, 1.48749),
        (27.583, 6.9066, 1.84666),
        (48.3051, d5, None),  # 5
        (29.5142, 1.1, 1.84666),
        (20.087, 5.9407, 1.48749),
        (-736.3842, 0.1, None),
        (43.7188, 3.309, 1.5168),
        (745.4483, 0.1, None),  # 10
        (32.9068, 3.6236, 1.48749),
        (191.0314, d12, None),
        (0.0, 1.5, None),
        (-55.8199, 3.0283, 1.80518),
        (-21.9569, 1.0, 1.50137),  # 15
        (447.9461, 0.6896, None),
        (-93.6497, 1.1, 1.81584),
        (62.4718, d18, None),
        (101.1392, 1.2, 1.84666),
        (29.7281, 5.0317, 1.788),  # 20
        (-110.178, d21, None),  # 21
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

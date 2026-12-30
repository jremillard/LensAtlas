"""Zoom projection lens, 13 elements, focal length 1 to 1.59, f/1.65 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d13, d22, d26
    1: (1.25, 1.83, 0.13, 0.03, 0.0005036637),
    2: (0.61, 1.29, 0.78, 0.57, -0.01473848),
    3: (0.41, 0.9, 1.08, 0.85, -0.01044368),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-101.0, 0.01765, 0.08028, 0.2682, -0.5926, 0.5053, -0.08093, -0.188, 0.06811, 0.09208, -0.01592, -0.06327, 0.0282),
    4: (-1.003, 0.009539, 0.1858, -0.2966, 0.6786, -0.7577, 0.03087, 0.4157, 0.01438, -0.2012, -0.06352, 0.1134, -0.0215),
    14: (0.0, 0.0, -0.2257, 0.0, 0.421, 0.0, -0.7636, 0.0, 0.6273, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, -0.1803, 0.0, 0.4055, 0.0, -0.7346, 0.0, 0.5555, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (3.187, 0.19, 1.713),  # 1
        (1.568, 0.41, None),
        (-178.759, 0.21, 1.491),
        (4.745, 0.84, None),
        (-2.447, 0.09, 1.4875),  # 5
        (3.078, d6, None),
        (23.533, 0.21, 1.834),
        (-6.517, 0.02, None),
        (3.565, 0.45, 1.834),
        (-3.565, 0.1, 1.8467),  # 10
        (-20.597, d11, None),
        (2.669, 0.2, 1.5891),
        (-9.551, d13, None),
        (-9.361, 0.09, 1.8035),
        (2.218, 0.16, None),  # 15
        (-6.348, 0.16, 1.5891),
        (-1.726, 0.02, None),
        (-1.468, 0.08, 1.7552),
        (2.214, 0.39, 1.497),
        (-2.214, 0.17, None),  # 20
        (11.482, 0.38, 1.7234),
        (-2.158, d22, None),
        (7.659, 0.28, 1.618),
        (-4.773, 0.78, None),
        (0.0, 1.65, 1.5163),  # 25
        (0.0, d26, None),  # 26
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

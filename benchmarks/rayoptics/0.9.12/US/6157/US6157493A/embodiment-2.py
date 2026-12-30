"""Zoom lens, 12 elements, 1 to 10 mm, f/2.8 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d12, d16, d18, d23
    1: (0.2415, 3.689, 1.0606, 1.2686, 0.4181205),
    2: (2.7414, 1.1891, 0.3786, 1.9506, 0.4183362),
    3: (3.5078, 0.4227, 1.0205, 1.3087, 0.4182788),
}

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 0.00401, 0.01039),
    18: (0.0, 0.02258, 0.001981),
}  # fmt: skip


def rows(d7, d12, d16, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (18.0269, 0.2559, 1.7552),  # 1
        (5.6609, 1.1602, 1.5168),
        (-49.6756, 0.0453, None),
        (5.3331, 0.8333, 1.5168),
        (45.2429, 0.0453, None),  # 5
        (4.6054, 0.6006, 1.5168),
        (10.8285, d7, None),
        (5.5912, 0.1811, 1.835),
        (1.3122, 0.5855, None),
        (-1.6928, 0.1359, 1.7859),  # 10
        (1.3974, 0.4664, 1.84666),
        (-10.4179, d12, None),
        (0.0, 0.3019, None),
        (2.7424, 0.5637, 1.58913),
        (-1.2558, 0.2717, 1.834),  # 15
        (-4.8511, d16, None),
        (7.3418, 0.6198, 1.58913),
        (-2.6349, d18, None),
        (0.0, 0.1811, 1.62004),
        (0.9057, 0.6793, 1.62041),  # 20
        (0.0, 0.3, None),
        (0.0, 0.5865, 1.5168),
        (0.0, d23, None),  # 23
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

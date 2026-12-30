"""Zoom lens, 11 elements, 1 to 9.68 mm, f/1.66 to 2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (0.14, 2.7, 1.32, 0.61, 0.5229301),
    2: (2.07, 0.77, 0.68, 1.25, 0.515889),
    3: (2.44, 0.4, 1.48, 0.45, 0.4965237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-1.85765, 0.0310022, 0.00610846, -0.00445233, 0.00212846, 0.0),
    13: (-1.22354, 0.00547986, 0.0145803, -0.00635403, 0.00167104, 0.0),
    16: (-11.1112, 0.100294, -0.0656495, -0.0310781, 0.116172, -0.0739088),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (7.55, 0.22, 1.84666),  # 1
        (3.593, 1.02, 1.696797),
        (-47.403, 0.05, None),
        (3.292, 0.69, 1.696797),
        (9.151, d5, None),  # 5
        (7.122, 0.14, 1.882997),
        (1.041, 0.46, None),
        (-1.33, 0.14, 1.719995),
        (1.33, 0.48, 1.84666),
        (-13.019, d10, None),  # 10
        (0.0, 0.22, None),
        (1.381, 0.89, 1.58313),
        (-5.439, 0.04, None),
        (2.136, 0.15, 1.84666),
        (1.264, d15, None),  # 15
        (2.258, 0.75, 1.58313),
        (-1.731, 0.14, 1.84666),
        (-3.6, d18, None),
        (0.0, 0.82, 1.51633),
        (0.0, d20, None),  # 20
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

"""Zoom lens, 3 elements, 1.1 to 3.3 mm, f/2.29 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.057  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (5.776, 0.6, 0.2992137),
    2: (1.965, 1.347, 0.2990578),
    3: (0.8, 2.005, 0.2985473),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.026532, -0.0050406, 0.00037256, -6.0834e-06),
    2: (0.0, 0.024195, -0.0062748, -0.0011447, 0.00026741),
    3: (0.0, -0.028621, -0.034253, 0.030036, -0.019887),
    4: (0.0, 0.25671, -3.0528, 22.536, -59.558),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (-5.0, 0.8, 1.522),  # 1
        (3.209, d2, None),
        (1.371, 2.524, 1.522),
        (-5.023, 0.2, None),
        (0.0, d5, None),  # 5
        (0.0, 0.8, 1.5168),
        (0.0, d7, None),  # 7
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

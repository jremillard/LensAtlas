"""Zoom lens, 8 elements, 3 to 11.2 mm, f/1.3 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d9, d17
    1: (10.1546, 10.2358, 5.44702),
    2: (1.5, 4.5436, 11.13101),
    3: (2.8306, 0.5, 15.15915),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -6.0401e-05, -2.0018e-06, 5.2062e-08, -3.5733e-09),
    11: (0.0, 0.0003, 1.0038e-06, -7.8727e-08, -1.545e-09),
}  # fmt: skip


def rows(d6, d9, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (26.08, 1.0, 1.834),  # 1
        (5.62, 4.0909, None),
        (-19.18, 1.0, 1.804),
        (22.12, 0.1, None),
        (14.42, 2.1652, 1.9229),  # 5
        (0.0, d6, None),
        (0.0, 0.175, 1.5168),
        (0.0, 0.0, None),
        (0.0, d9, None),
        (10.32, 2.6204, 1.6899),  # 10
        (-63.98, 0.1, None),
        (15.47, 1.0, 1.8467),
        (7.26, 4.1, 1.6968),
        (-16.93, 0.1, None),
        (21.09, 1.2726, 1.834),  # 15
        (4.0, 2.9754, 1.4875),
        (23.19, d17, None),  # 17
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

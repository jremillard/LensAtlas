"""Zoom lens, 12 elements, 36.2 to 169.8 mm, f/4.63 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d16, d21
    1: (2.0, 18.027, 6.292892),
    2: (13.158, 11.016, 28.297465),
    3: (34.547, 2.511, 45.306203),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -0.00041683, -5.0878e-07, -1.8541e-07, -2.329e-10, 2.5902e-12),
    17: (0.0, 0.00010052, 1.1213e-08, 6.68e-09, -9.1648e-11, 6.8257e-13),
}  # fmt: skip


def rows(d5, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (62.696, 1.5, 1.84666),  # 1
        (38.698, 3.1, 1.5168),
        (-430.048, 0.15, None),
        (25.615, 2.8, 1.5168),
        (45.867, d5, None),  # 5
        (-47.839, 1.1, 1.7725),
        (10.635, 0.769, None),
        (10.846, 2.0, 1.70055),
        (-83.303, 1.0, 1.7725),
        (30.98, 2.998, None),  # 10
        (69.968, 1.6, 1.4914),
        (-22.206, 0.267, None),
        (-81.132, 1.0, 1.84666),
        (25.136, 1.528, None),
        (30.699, 4.0, 1.5168),  # 15
        (-9.152, d16, None),
        (-19.378, 2.2, 1.4914),
        (-16.169, 3.001, None),
        (-10.946, 1.5, 1.7725),
        (67.858, 3.5, 1.75),  # 20
        (-72.316, d21, None),  # 21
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

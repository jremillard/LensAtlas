"""Zoom lens, 6 elements, 52.5 to 9.25 mm, f/2.17 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (30.982, 1.4, 9.0, 5.0, 14.757705),
    2: (14.726, 17.656, 4.977, 9.023, 14.760492),
    3: (2.0, 30.382, 7.05, 6.95, 14.760925),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00010026, -1.0307e-06, -3.1344e-09),
    10: (0.0, -5.6905e-05, 1.9832e-07, -6.4948e-09),
    12: (0.0, 2.3776e-07, 3.0464e-08, -2.5016e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (29.526, 1.5, 1.84666),  # 1
        (20.795, 1.4, None),
        (22.329, 5.1, 1.713),
        (392.438, d4, None),
        (-67.208, 1.2, 1.7725),  # 5
        (8.412, 3.7, None),
        (61.292, 1.9, 1.84666),
        (-70.382, d8, None),
        (0.0, d9, None),
        (25.172, 7.3, 1.618),  # 10
        (-10.512, 1.5, 1.84666),
        (-16.357, d12, None),
        (0.0, 5.0, 1.5168),
        (0.0, d14, None),  # 14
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

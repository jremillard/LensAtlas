"""Zoom lens, 9 elements, 5.8 to 27.56 mm, f/2.88 to 4.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.29  # no value depends on it

POSITIONS = {  # d3, d9, d15, d21
    1: (0.4, 15.19, 5.99, 0.796571),
    2: (13.37, 2.03, 10.44, 3.479679),
    3: (14.9, 0.9, 14.52, 2.772557),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.321855, -0.000191029, -3.9465e-06, 7.12847e-07, 6.63382e-08),
    12: (0.0, 0.000452627, 9.42567e-07, 1.67443e-06, 0.0),
    16: (0.0, 1.1249e-05, 5.9262e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (28.791, 0.8, 1.84666),  # 1
        (21.383, 3.0, 1.696797),
        (-655.389, d3, None),
        (53.14, 0.65, 1.882997),
        (6.495, 2.62, None),  # 5
        (-22.629, 0.6, 1.696797),
        (26.474, 0.6, None),
        (14.047, 1.7, 1.84666),
        (7035.019, d9, None),
        (0.0, -0.5, None),  # 10
        (7.423, 2.3, 1.58913),
        (-18.799, 0.1, None),
        (4.623, 1.7, 1.48749),
        (11.276, 1.1, 1.84666),
        (3.468, d15, None),  # 15
        (10.807, 2.0, 1.7433),
        (103.972, 1.38, None),
        (0.0, 0.36, 1.51633),
        (0.0, 0.36, None),
        (0.0, 0.58, 1.51633),  # 20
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

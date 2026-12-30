"""Zoom lens, 8 elements, 6.75 to 17.62 mm, f/2.88 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d10, d13, d17
    1: (15.37, 3.91, 2.36, 1.620546),
    2: (6.05, 3.9, 8.65, 1.619567),
    3: (2.3, 3.52, 15.32, 1.62296),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.24318, 0.000473453, 9.28313e-07, -2.12052e-08, 1.11929e-10),
    8: (0.209553, -0.000519937, -5.60937e-06, -1.03207e-06, 4.79022e-08),
}  # fmt: skip


def rows(d4, d10, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (88.033, 1.5, 1.80238),  # 1
        (5.336, 2.15, None),
        (9.867, 2.14, 1.846659),
        (27.614, d4, None),
        (0.0, 0.8, None),  # 5
        (7.073, 2.0, 1.696797),
        (-49.011, 0.2, None),
        (13.188, 2.25, 1.7433),
        (-6.389, 0.7, 1.749497),
        (5.043, d10, None),  # 10
        (181.307, 0.6, 1.698947),
        (16.719, 1.8, 1.696797),
        (-30.566, d13, None),
        (18.0, 2.0, 1.513275),
        (-53.888, 1.5, None),  # 15
        (0.0, 3.1, 1.51633),
        (0.0, d17, None),  # 17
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

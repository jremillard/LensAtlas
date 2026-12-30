"""Video zoom lens with plastic lenses, 9 elements, 10 to 60 mm, f/2.1 to f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d8, d13, d17, d19
    1: (0.43, 24.0, 7.73, 10.63, 0.01600762),
    2: (14.83, 9.59, 4.42, 13.94, 0.01936329),
    3: (20.95, 3.48, 8.16, 10.2, 0.03903271),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.67e-06, -3.85e-09, -9.66e-12, 3.01e-14),
    10: (0.0, -1.06e-05, -2.85e-07, -1.96e-10, 1.44e-10),
    11: (0.0, 6.56e-05, -1.43e-07, -3.97e-10, 1.44e-10),
    14: (0.0, -3.9e-05, 0.0, 0.0, 0.0),
    16: (0.0, -4.38e-05, 0.0, 0.0, 0.0),
    17: (0.0, 4.57e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.42, 1.71, 1.805),  # 1
        (17.95, 6.86, 1.589),
        (-151.99, d3, None),
        (21.02, 1.14, 1.834),
        (9.27, 3.92, None),  # 5
        (-12.32, 1.14, 1.697),
        (11.69, 3.29, 1.847),
        (0.0, d8, None),
        (0.0, 0.57, None),
        (15.08, 4.29, 1.589),  # 10
        (-21.86, 4.01, None),
        (-24.16, 1.14, 1.847),
        (83.03, d13, None),
        (20.59, 1.14, 1.586),
        (11.41, 1.82, None),  # 15
        (13.6, 6.43, 1.492),
        (-13.41, d17, None),
        (0.0, 8.29, 1.517),
        (0.0, d19, None),  # 19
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

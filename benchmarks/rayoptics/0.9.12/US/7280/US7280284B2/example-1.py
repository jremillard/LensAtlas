"""Zoom lens, 18 elements, 9.5 to 18.3 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.48  # no value depends on it

POSITIONS = {  # d16, d17, d31
    1: (27.5, 0.9, 35.8),
    2: (4.4, 7.8, 44.9),
    3: (0.5, 0.7, 56.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.54e-05, -2.79e-08, 1.9e-11, -6.99e-15),
    4: (0.0, 1.83e-05, 2.77e-08, -1.62e-10, 7.05e-14),
    31: (0.0, 1.01e-05, -7.24e-29, 7.02e-11, -5.76e-13),
}  # fmt: skip


def rows(d16, d17, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (48.89, 3.4, 1.7859),  # 1
        (32.03, 5.3, None),
        (118.85, 4.0, 1.6935),
        (25.43, 10.6, None),
        (81.92, 2.6, 1.497),  # 5
        (21.01, 9.5, None),
        (-83.56, 2.4, 1.497),
        (29.65, 7.0, None),
        (44.78, 9.4, 1.58144),
        (-22.78, 1.6, 1.8061),  # 10
        (-45.86, 5.8, None),
        (-45.98, 2.0, 1.60569),
        (112.25, 0.7, None),
        (82.46, 3.0, 1.63219),
        (-41.85, 1.4, 1.8061),  # 15
        (-130.83, d16, None),
        (0.0, d17, None),
        (19.89, 1.7, 1.84423),
        (14.81, 4.7, 1.50277),
        (2023.35, 0.1, None),  # 20
        (23.26, 1.3, 1.83481),
        (11.92, 14.5, 1.47601),
        (-13.77, 0.9, 1.78904),
        (-169.86, 0.1, None),
        (58.06, 6.0, 1.43875),  # 25
        (-16.96, 0.3, None),
        (-1187.28, 2.0, 1.883),
        (17.55, 5.0, 1.497),
        (-122.49, 0.0, None),
        (155.04, 2.0, 1.48749),  # 30
        (-73.19, d31, None),  # 31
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

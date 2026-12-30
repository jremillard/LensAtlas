"""Zoom projection lens, 13 elements, 8.1 to 9.4 mm, f/1.8 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.41  # no value depends on it

POSITIONS = {  # d8, d10, d13, d17
    1: (32.092, 41.461, 36.41, 3.4),
    2: (28.791, 36.12, 48.051, 0.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 2.16e-05, -3.663e-08, 4.387e-11, -3.115e-14, 8.363e-18),
    6: (0.0, 1.525e-05, -3.888e-08, 1.461e-11, -2.185e-15, -1.166e-17),
    23: (0.0, -2.248e-05, -5.03e-08, 4.489e-10, -9.061e-13, 2.194e-17),
    24: (0.0, 4.398e-06, -3.465e-08, 3.882e-10, -5.031e-13, 0.0),
}  # fmt: skip


def rows(d8, d10, d13, d17):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (74.615, 4.5, 1.6968),  # 1
        (39.928, 10.036, None),
        (60.548, 3.979, 1.8061),
        (31.709, 12.063, None),
        (145.091, 4.1, 1.52996),  # 5
        (29.343, 14.395, None),
        (-126.313, 2.7, 1.48749),
        (47.436, d8, None),
        (409.828, 9.5, 1.834),
        (-79.798, d10, None),  # 10
        (175.525, 12.5, 1.6968),
        (-50.802, 2.5, 1.84666),
        (-86.365, d13, None),
        (0.0, 0.851, None),
        (-43.509, 2.731, 1.7552),  # 15
        (-19.132, 1.7, 1.834),
        (-289.07, d17, None),
        (55.338, 7.096, 1.48749),
        (-14.01, 1.7, 1.834),
        (-153.978, 0.15, None),  # 20
        (50.383, 8.0, 1.48749),
        (-22.123, 0.636, None),
        (-177.536, 4.5, 1.58313),
        (-26.275, 1.0, None),
        (0.0, 27.5, 1.51633),  # 25
        (0.0, 9.306, None),  # 26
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
print(json.dumps(out))

"""Projection zoom lens, 13 elements, 17.79 to 26.69 mm, f/1.4 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.89  # no value depends on it

POSITIONS = {  # d6, d8, d10, d15, d17, d22
    1: (14.976, 9.137, 28.921, 0.8, 7.207, 0.6),
    2: (5.495, 0.884, 25.14, 15.494, 7.111, 7.517),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.11, 2.831896e-05, -5.454844e-08, 8.36631e-11, -6.144841e-14, -4.148633e-19, 2.879177e-20),
    2: (0.355, 5.03994e-05, -8.526254e-08, 1.360817e-10, -8.673815e-14, -3.792207e-17, 9.713868e-20),
    16: (0.0, -0.0001102896, 3.732354e-07, 7.272159e-10, -1.957892e-11, 9.916072e-14, -1.70652e-16),
    17: (0.0, -0.000124304, 4.42568e-07, 5.26979e-10, -2.39735e-11, 1.35546e-13, -2.61793e-16),
}  # fmt: skip


def rows(d6, d8, d10, d15, d17, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-30.527, 3.8, 1.5311),  # 1
        (-32.282, 0.25, None),
        (223.125, 1.5, 1.48749),
        (23.114, 10.382, None),
        (-42.15, 1.2, 1.497),  # 5
        (54.4, d6, None),
        (176.295, 4.3, 1.8042),
        (-82.3, d8, None),
        (56.2, 4.1, 1.59522),
        (-828.8, d10, None),  # 10
        (68.46, 8.0, 1.58913),
        (-27.72, 1.3, 1.834),
        (-60.2, 0.582, None),
        (-76.4, 2.8, 1.8042),
        (-49.2, d15, None),  # 15
        (35.835, 1.7, 1.80625),
        (19.441, d17, None),
        (-25.08, 1.1, 1.69895),
        (41.8, 6.9, 1.48749),
        (-39.1, 0.16, None),  # 20
        (151.0, 6.7, 1.8042),
        (-37.0, d22, None),
        (61.6, 4.35, 1.6968),
        (-355.0, 2.0, None),
        (0.0, 28.0, 1.5168),  # 25
        (0.0, 9.061, None),  # 26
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

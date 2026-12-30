"""Zoom lens, 12 elements, 10.3 to 19.8 mm, f/3.5 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.52  # no value depends on it

POSITIONS = {  # d6, d11, d17, d22
    1: (22.07, 1.0, 11.08, 36.529728),
    2: (11.66, 6.92, 5.16, 44.159531),
    3: (6.92, 10.47, 1.61, 51.775181),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.21103e-05, -4.0735e-08, 6.98306e-11, -6.88215e-14, 3.05918e-17),
    22: (0.0, 5.68063e-05, 2.92257e-07, -1.66003e-10, 2.90448e-11, -7.13569e-14),
}  # fmt: skip


def rows(d6, d11, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (855.604, 2.2, 1.6779),  # 1
        (18.638, 16.19, None),
        (-104.987, 1.2, 1.834807),
        (20.466, 1.25, None),
        (20.302, 4.5, 1.84666),  # 5
        (55.84, d6, None),
        (163.166, 1.1, 1.834),
        (12.506, 4.59, 1.536535),
        (-114.891, 0.09, None),
        (23.328, 2.8, 1.576559),  # 10
        (-37.016, d11, None),
        (0.0, 1.5, None),
        (-30.8, 1.2, 1.767079),
        (79.785, 0.16, None),
        (59.68, 1.0, 1.589407),  # 15
        (18.409, 2.6, 1.771912),
        (467.942, d17, None),
        (16.276, 5.4, 1.43875),
        (-29.89, 0.09, None),
        (-174.128, 0.75, 1.834),  # 20
        (14.196, 5.7, 1.48749),
        (-28.27, d22, None),  # 22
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

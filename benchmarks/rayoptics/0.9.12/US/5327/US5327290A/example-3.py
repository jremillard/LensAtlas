"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.204, 7.724572),
    2: (4.907, 22.00692),
    3: (2.04, 42.98713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, -1.2226e-05, -1.0475e-08, 4.9965e-11, 0.0, 0.0),
    4: (0.0, 2.1838e-07, 2.0884e-08, 5.7958e-11, 0.0, 0.0),
    6: (-1.0, 3.65e-05, 5.8936e-08, -4.8977e-10, -1.4097e-11, 2.0479e-13),
    8: (0.0, 5.0828e-05, 3.0784e-07, -1.3168e-09, -4.0828e-11, 4.6214e-13),
    10: (0.0, 1.0283e-05, 1.2446e-07, -4.8134e-09, 7.8053e-11, 1.6921e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (19.47, 1.8, 1.5168),  # 1
        (-370.939, 0.95, None),
        (-18.934, 1.0, 1.77551),
        (-44.051, 4.675, None),
        (-572.21, 3.5, 1.5168),  # 5
        (-14.294, 2.0, None),
        (0.0, d7, None),
        (-27.893, 4.0, 1.75),
        (-29.1, 6.0, None),
        (-10.986, 1.044, 1.7545),  # 10
        (-39.051, d11, None),  # 11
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

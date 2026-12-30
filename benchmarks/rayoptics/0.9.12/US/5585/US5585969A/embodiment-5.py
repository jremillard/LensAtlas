"""Zoom lens, 17 elements, 29 to 203.98 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d30
    1: (1.86, 18.37, 1.32, 10.33, 39.514478),
    2: (15.41, 13.36, 2.7, 7.9, 48.183499),
    3: (39.2, 1.54, 7.55, 1.49, 66.647182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -1.489448e-05, -2.616801e-08, -4.297861e-11, 0.0),
    27: (0.0, -1.8986e-07, -6.740544e-08, 2.211968e-10, -3.578065e-12),
}  # fmt: skip


def rows(d5, d13, d19, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (138.95, 2.0, 1.84666),  # 1
        (60.991, 9.0, 1.618),
        (-518.12, 0.12, None),
        (51.06, 5.5, 1.713),
        (155.57, d5, None),  # 5
        (125.968, 1.2, 1.726),
        (14.83, 5.8, None),
        (-45.71, 1.1, 1.804),
        (52.639, 0.1, None),
        (26.146, 4.6, 1.84666),  # 10
        (-37.002, 0.71, None),
        (-28.05, 1.1, 1.883),
        (58.411, d13, None),
        (0.0, 0.0, None),
        (23.692, 1.15, 1.84666),  # 15
        (15.865, 4.47, 1.62299),
        (-587.291, 0.12, None),
        (30.612, 3.2, 1.49782),
        (-59.203, d19, None),
        (-46.719, 3.82, 1.834),  # 20
        (-12.645, 1.1, 1.804),
        (125.734, d22, None),
        (64.646, 4.41, 1.6968),
        (-24.112, 1.2, 1.84666),
        (-35.91, 0.18, None),  # 25
        (89.655, 4.04, 1.48749),
        (-28.938, 0.53, None),
        (-26.745, 5.48, 1.57501),
        (-12.53, 1.2, 1.804),
        (18507.355, d30, None),  # 30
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

"""Zoom lens, 7 elements, 39.144 to 101.899 mm, f/4.6 to 8.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.69, 7.004147),
    2: (7.55, 30.276329),
    3: (2.5, 67.860831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.4388, 4.76022e-06, -1.64739e-07, 4.38222e-09, -5.48323e-11),
    9: (-62.65354, 1.52319e-05, 1.76511e-07, -1.40022e-09, 1.54275e-11),
    10: (0.27526, -5.56274e-06, 7.50615e-08, -2.48742e-09, 1.65569e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (15.487, 2.18, 1.56732),  # 1
        (34.102, 1.43, None),
        (-17.955, 1.5, 1.835),
        (15.669, 3.58, 1.58913),
        (-21.711, 1.45, None),  # 5
        (59.65, 3.37, 1.58313),
        (-18.281, 0.5, None),
        (0.0, d8, None),
        (-129.2, 3.33, 1.702),
        (-22.505, 2.64, None),  # 10
        (-13.068, 1.5, 1.7433),
        (-430.928, 2.5, None),
        (-24.78, 1.8, 1.48749),
        (-48.116, d14, None),  # 14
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

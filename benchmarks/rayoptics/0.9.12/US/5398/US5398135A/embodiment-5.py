"""Zoom lens, 7 elements, 38.7 to 103.2 mm, f/4.6 to 9.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.01, 7.803514),
    2: (8.47, 31.38478),
    3: (3.8, 70.2882),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.661857, 8.04694e-06, 7.08563e-10, 5.43693e-10, 1.44455e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (19.435, 2.29, 1.56185),  # 1
        (47.865, 1.66, None),
        (-18.087, 1.5, 1.883),
        (72.955, 1.27, None),
        (105.987, 5.0, 1.49336),  # 5
        (-20.603, 0.1, None),
        (31.127, 3.4, 1.48749),
        (-20.446, d8, None),
        (-49.361, 3.08, 1.54607),
        (-16.593, 2.41, None),  # 10
        (-15.94, 1.5, 1.755),
        (-128.425, 3.39, None),
        (-15.217, 1.5, 1.48749),
        (-38.014, d14, None),  # 14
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

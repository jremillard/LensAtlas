"""Projection zoom lens, 13 elements, 5.38 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.27  # no value depends on it

POSITIONS = {  # d8
    1: (33.51,),
    2: (33.38,),
    3: (33.62,),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 6.7013e-06, -4.0543e-08, 4.3219e-12),
    8: (-1.7808, 8.7386e-05, -3.3775e-07, 3.5498e-10),
    16: (-0.595, -2.184e-05, -8.7172e-08, 9.5653e-11),
    17: (-1.662, 1.9878e-06, -1.1155e-07, 0.0),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (44.021, 2.4, 1.91082),  # 1
        (31.318, 8.81, None),
        (39.417, 1.8, 1.816),
        (22.895, 9.89, None),
        (62.295, 2.0, 1.618),  # 5
        (18.626, 7.66, None),
        (19.494, 2.0, 1.53116),
        (10.554, d8, None),
        (45.78, 2.0, 1.834),
        (14.745, 6.0, 1.62004),  # 10
        (-24.938, 2.0, 1.834),
        (-256.847, 0.67, None),
        (57.066, 2.6, 1.84666),
        (-71.889, 1.5, None),
        (0.0, 15.0, None),  # 15
        (-239.088, 3.5, 1.82115),
        (-15.735, 0.1, None),
        (-24.717, 1.3, 1.84666),
        (16.315, 6.84, 1.497),
        (-20.569, 0.2, None),  # 20
        (-38.643, 1.2, 1.84666),
        (-358.7, 0.2, None),
        (43.122, 8.01, 1.48749),
        (-18.098, 3.0, None),
        (0.0, 23.0, 1.51633),  # 25
        (0.0, 3.01, None),  # 26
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

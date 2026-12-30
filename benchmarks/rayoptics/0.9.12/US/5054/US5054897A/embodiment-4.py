"""Video lens, 8 elements, 9 to 18 mm, f/2 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d17
    1: (18.752, 12.76564),
    2: (8.859, 15.90403),
    3: (1.863, 20.34192),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.54052, -4.1292e-05, -2.6739e-07),
    6: (-1.48198, -1.307e-05, 9.1566e-08),
    12: (-0.048243, -6.2615e-06, 0.0),
    14: (2.3435, -1.4813e-05, 8.3069e-07),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (16.341, 1.1, 1.8061),  # 1
        (8.002, 3.47, None),
        (720.186, 1.5, 1.4997),
        (12.685, 1.09, None),
        (12.882, 2.5, 1.585),  # 5
        (46.704, d6, None),
        (0.0, 1.2, 1.49154),
        (0.0, 1.5, None),
        (0.0, 1.5, None),
        (56.099, 2.7, 1.5168),  # 10
        (-23.232, 0.2, None),
        (9.013, 5.3, 1.49154),
        (-32.337, 0.55, None),
        (-20.562, 3.12, 1.585),
        (7.546, 1.26, None),  # 15
        (16.028, 2.8, 1.5168),
        (-19.28, d17, None),  # 17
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

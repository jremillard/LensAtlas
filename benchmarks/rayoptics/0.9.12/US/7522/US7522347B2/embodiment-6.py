"""Zoom lens, 7 elements, 6.42 to 18.49 mm, f/1.84 to 3.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13, d17
    1: (14.83968, 1.89368, 2.48563, 3.31078, 0.50015),
    2: (7.18523, 6.35451, 2.12545, 2.34496, 0.50001),
    3: (2.75812, 10.5089, 3.45724, 1.59995, 0.49931),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.7279, 0.0, 5.248e-06, -6.5711e-08),
    3: (-3.2269, -1.3187e-05, 6.6781e-06, -5.4466e-08),
    5: (-1.8346, -0.00031046, -2.2024e-05, -1.4954e-07),
    6: (-5.2682, -0.00037806, -3.7399e-06, -2.7381e-07),
    7: (0.1385, 6.1956e-05, 1.9211e-05, 7.5338e-07),
    10: (0.0, -0.00054575, 1.3347e-05, 0.0),
    12: (0.0, -0.00027359, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-14.0769, 0.8, 1.497),  # 1
        (13.0399, 0.4353, 1.63494),
        (20.2304, d3, None),
        (0.0, 0.3, None),
        (8.3137, 1.8433, 1.83481),  # 5
        (-28.3034, 0.0791, None),
        (7.289, 1.7325, 1.83481),
        (-234.951, 0.4, 1.8081),
        (3.945, d9, None),
        (-66.2077, 0.5, 1.52542),  # 10
        (15.5, d11, None),
        (48.9767, 1.38, 1.83481),
        (-9.8, d13, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, d17, None),  # 17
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

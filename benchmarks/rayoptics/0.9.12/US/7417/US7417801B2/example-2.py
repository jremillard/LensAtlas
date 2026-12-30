"""Zoom lens, 11 elements, 5 to 49.83 mm, f/3.5 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d18, d22
    1: (0.7, 12.74, 4.51, 3.65),
    2: (10.18, 5.35, 15.51, 1.2),
    3: (21.03, 0.7, 20.46, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, 0.00183055, 0.00015834, -5.15039e-06),
    18: (0.0, 0.00326142, 0.000217858, 1.68617e-07),
    19: (0.0, -0.000359496, 4.97775e-05, -1.00276e-06),
    22: (0.0, -0.000368937, 5.81675e-05, -1.07259e-06),
}  # fmt: skip


def rows(d4, d10, d18, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (28.87, 0.8, 1.84666),  # 1
        (14.159, 0.5, None),
        (14.802, 3.34, 1.863),
        (402.982, d4, None),
        (27.405, 0.8, 1.883),  # 5
        (5.248, 2.43, None),
        (-13.063, 0.8, 1.83839),
        (19.289, 0.88, None),
        (15.755, 1.45, 1.92286),
        (-72.487, d10, None),  # 10
        (0.0, 0.5, None),
        (7.832, 1.62, 1.67302),
        (45.74, 0.12, None),
        (8.0, 1.82, 1.67264),
        (-13.845, 0.7, 1.90537),  # 15
        (11.229, 1.1, None),
        (25.135, 1.2, 1.53048),
        (472.019, d18, None),
        (-341.116, 0.7, 1.62017),
        (16.082, 0.3, None),  # 20
        (10.975, 2.69, 1.53048),
        (-17.789, d22, None),
        (0.0, 1.36, 1.5168),
        (0.0, 1.0, None),  # 24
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

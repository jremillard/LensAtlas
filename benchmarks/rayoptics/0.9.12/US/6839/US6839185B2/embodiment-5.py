"""Compact wide zoom lens for a digital camera, 5.97-16.9 mm, f/2.63, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d16, d18, d20
    1: (19.405, 3.699, 4.5, 0.994078),
    2: (7.72, 8.423, 4.725, 0.9932045),
    3: (1.5, 18.227, 3.147, 0.9918887),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    6: (0.0, -0.000377077, -7.57114e-06, 3.24559e-07, -2.06841e-08, 4.43898e-10, -1.72365e-12, -9.21068e-14, 7.60642e-16),
    10: (0.0, -9.00752e-05, 3.09052e-08, -7.16556e-08, 2.25617e-09, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 0.000102677, 1.82551e-05, -1.97083e-06, 9.81276e-08, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, -1.59462e-05, 4.76213e-06, -2.24929e-07, 4.30948e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (56.496, 1.2, 1.7725),  # 1
        (16.278, 0.72, None),
        (23.189, 1.2, 1.7725),
        (9.559, 0.96, None),
        (13.135, 1.2, 1.8061),  # 5
        (7.003, 2.87, None),
        (14.607, 2.69, 1.72825),
        (0.0, d8, None),
        (0.0, 1.0, None),
        (9.56, 1.82, 1.7725),  # 10
        (55.32, 1.96, None),
        (12.112, 1.78, 1.84666),
        (5.0, 2.75, 1.58913),
        (7.662, 0.42, None),
        (21.473, 1.59, 1.48749),  # 15
        (-23.241, d16, None),
        (18.125, 1.85, 1.58913),
        (137.234, d18, None),
        (0.0, 1.43, 1.5168),
        (0.0, d20, None),  # 20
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

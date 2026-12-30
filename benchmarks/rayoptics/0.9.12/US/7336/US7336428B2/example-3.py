"""Zoom lens, 8 elements, 3.995 to 17.995 mm, f/2.77 to 4.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.2  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (27.65, 3.8, 4.77),
    2: (10.79, 13.22, 3.08),
    3: (2.05, 27.89, 1.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.09346e-22, 7.42289e-06, -8.34361e-08, 2.82193e-10),
    4: (-0.145, -0.000276977, 8.02851e-06, -1.22644e-07, -8.03256e-13),
    8: (-4.326, 3.58731e-06, 1.37882e-06, -1.1829e-07, 3.5721e-09),
    15: (27.818, -0.0005163, -6.6341e-07, -1.73194e-06, -5.52968e-10),
    16: (0.0, -0.000287839, 4.8582e-05, -5.3416e-06, 1.27186e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (4500.383, 1.32, 1.7725),  # 1
        (9.359, 2.41, None),
        (24.524, 1.39, 1.7433),
        (8.963, 2.41, None),
        (17.943, 2.89, 1.84666),  # 5
        (284.297, d6, None),
        (0.0, 0.5, None),
        (19.436, 1.53, 1.7433),
        (137.997, 0.18, None),
        (11.381, 3.19, 1.7725),  # 10
        (4390.531, 3.25, 1.84666),
        (8.26, 0.69, None),
        (26.872, 2.09, 1.48749),
        (-12.935, d14, None),
        (24.5, 1.9, 1.497),  # 15
        (-24.796, d16, None),
        (0.0, 0.76, 1.54771),
        (0.0, 0.44, None),
        (0.0, 0.4, 1.51633),
        (0.0, 0.6, None),  # 20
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

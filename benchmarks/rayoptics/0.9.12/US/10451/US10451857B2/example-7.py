"""Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.58 to 3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (10.27, 9.0, 7.92, 1.53, 32.088),
    2: (11.96, 3.68, 4.57, 3.06, 37.51),
    3: (11.49, 0.8, 0.8, 4.65, 42.907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 7.6234e-05, -1.5415e-07, 2.5366e-10, -8.4776e-14, -4.8871e-16, 8.76e-19, -7.4076e-22),
    4: (0.0, 7.4068e-05, -8.5135e-08, -1.0818e-10, 7.2425e-13, 4.4639e-16, -7.1712e-18, 8.5656e-21),
    27: (0.393934714, 1.5354e-05, 3.8223e-08, -3.4304e-10, 1.0072e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (53.492, 2.3, 1.90366),  # 1
        (26.233, 6.5, None),
        (-67.458, 4.0, 1.53159),
        (-187.393, 3.0, None),
        (54.685, 2.0, 1.92286),  # 5
        (28.402, d6, None),
        (62.981, 7.23, 1.74077),
        (-48.178, 0.3, None),
        (500.0, 1.5, 1.497),
        (16.74, 7.19, None),  # 10
        (-49.641, 5.59, 1.64769),
        (-16.24, 1.8, 1.7725),
        (-672.705, d13, None),
        (72.632, 4.94, 1.72),
        (-62.077, d15, None),  # 15
        (25.305, 3.22, 1.6968),
        (41.551, 10.16, None),
        (24.98, 3.89, 1.497),
        (-76.791, 0.3, None),
        (0.0, d20, None),  # 20
        (-77.93, 1.5, 1.8061),
        (12.959, 4.72, 1.48749),
        (-43.39, 2.27, None),
        (-15.48, 1.6, 1.8061),
        (-23.073, 0.3, None),  # 25
        (90.115, 4.45, 1.51633),
        (-20.913, d27, None),
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 29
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

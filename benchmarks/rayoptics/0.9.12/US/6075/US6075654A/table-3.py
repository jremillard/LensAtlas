"""Zoom lens, 9 elements, 23.58 to 91.08 mm, f/5.7 to 9.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d19
    1: (1.215, 7.771, 4.100193),
    2: (7.487, 1.499, 49.533445),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0024559, -4.698024e-05, -4.017274e-07, -7.777721e-09, -1.773247e-10),
    15: (-0.5266358, 9.636409e-05, 4.45921e-07, 5.504593e-09, 1.806336e-10),
    16: (-1.2573678, 2.272877e-05, 4.98837e-08, 2.458134e-09, -3.671636e-13),
    17: (0.6945834, 9.168558e-06, -8.728985e-08, -7.295418e-09, 7.104474e-11),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (33.949, 1.25, 1.57462),  # 1
        (60.539, 0.89, None),
        (-24.124, 1.2, 1.834),
        (-314.036, 0.1, None),
        (12.742, 3.13, 1.48749),  # 5
        (500.956, 2.0, None),
        (0.0, d7, None),
        (-15.0, 1.0, 1.69814),
        (-27.729, 0.1, None),
        (12.97, 1.72, 1.48749),  # 10
        (-77.67, 1.84, None),
        (19.243, 1.0, 1.834),
        (13.276, 0.46, None),
        (23.78, 1.92, 1.63915),
        (-24.707, d15, None),  # 15
        (-8.136, 1.4, 1.49023),
        (-12.175, 0.2, None),
        (-10.765, 1.3, 1.6598),
        (0.0, d19, None),  # 19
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
print(json.dumps(out))

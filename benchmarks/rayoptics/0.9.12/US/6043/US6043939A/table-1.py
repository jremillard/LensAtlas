"""Zoom lens, 9 elements, 23.83 to 87.3 mm, f/5.7 to 9.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (3.49, 8.94, 3.274907),
    2: (12.4, 1.68, 38.954354),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0052914, -8.13299e-05, -2.019424e-07, -4.03458e-09, -2.6135e-11),
    15: (-0.2862547, 5.392107e-05, 3.418549e-07, 7.225541e-09, 5.483224e-11),
    16: (-1.565352, 3.673472e-05, 1.46835e-07, -4.638741e-09, -9.780608e-11),
    17: (0.3636807, -3.604812e-05, -3.494592e-07, -2.384278e-09, -6.824539e-11),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (33.366, 4.55, 1.57698),  # 1
        (-48.979, 0.35, None),
        (-31.251, 1.03, 1.834),
        (109.027, 0.1, None),
        (9.89, 1.06, 1.49),  # 5
        (18.073, d6, None),
        (0.0, 1.45, None),
        (-7.569, 1.0, 1.58583),
        (-10.746, 0.1, None),
        (15.551, 1.99, 1.48749),  # 10
        (-16.559, 0.72, None),
        (-318.548, 1.0, 1.834),
        (24.285, 0.4, None),
        (83.925, 1.66, 1.78351),
        (-21.065, d15, None),  # 15
        (-8.448, 1.01, 1.49023),
        (-15.226, 0.14, None),
        (-12.291, 1.0, 1.68813),
        (-350.071, d19, None),  # 19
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

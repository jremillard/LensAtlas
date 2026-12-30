"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (17.575, 8.55, 35.268203),
    2: (8.269, 17.969, 35.258293),
    3: (1.5, 30.911, 35.239913),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.8346e-05, -1.0323e-07, 1.0047e-09, -2.3578e-12, 6.2032e-15),
    3: (0.0, -8.5642e-05, 4.8474e-08, -3.3489e-09, -1.3053e-11, 1.9753e-14),
    4: (0.0, -8.4277e-05, 2.1387e-07, -7.4796e-09, 5.7863e-11, -2.2798e-13),
    6: (0.0, -6.3596e-06, -4.512e-08, 5.8667e-10, -3.6849e-12, 1.7484e-14),
    8: (0.0, 6.8365e-05, 7.3118e-08, -5.2986e-09, -1.1807e-12, -1.7058e-13),
    9: (0.0, 0.0001421, 3.3461e-07, 2.0657e-09, -1.6907e-11, -4.0581e-13),
    11: (0.0, 2.4421e-06, -5.3652e-08, 1.8992e-10, 1.7396e-12, -1.3502e-14),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (208.57, 1.506, 1.765),  # 1
        (18.987, 4.402, None),
        (40.293, 4.077, 1.7552),
        (80.378, d4, None),
        (0.0, 3.0, None),  # 5
        (14.279, 5.979, 1.5817),
        (-218.016, 4.311, None),
        (-68.183, 2.443, 1.84666),
        (772.189, d9, None),
        (26.286, 2.0, 1.7552),  # 10
        (22.664, d11, None),  # 11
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

"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (17.847, 8.55, 35.478249),
    2: (8.383, 18.092, 35.479641),
    3: (1.5, 31.201, 35.480844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.7822e-05, -1.8778e-07, 1.7125e-09, -5.53e-12, 8.9015e-15),
    3: (0.0, -8.8818e-05, 3.5151e-08, -3.203e-09, -1.4464e-11, -9.6551e-15),
    4: (0.0, -8.3456e-05, 1.9935e-07, -7.6025e-09, 5.7417e-11, -2.2543e-13),
    6: (0.0, -9.0151e-06, -3.3757e-08, 5.1608e-10, -6.8367e-12, 4.805e-14),
    8: (0.0, 6.4998e-05, 7.94e-08, -5.9785e-09, -1.5563e-12, -1.4159e-13),
    9: (0.0, 0.00014246, 3.5522e-07, 2.1568e-09, -1.7099e-11, -4.1025e-13),
    10: (0.0, -2.5095e-06, 8.2889e-08, -4.5433e-10, -1.4266e-12, 1.2531e-14),
    11: (0.0, 2.0154e-06, -7.5372e-10, 2.912e-10, -4.3587e-12, 1.3713e-14),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (523.412, 1.503, 1.765),  # 1
        (17.938, 4.527, None),
        (41.257, 4.067, 1.7552),
        (141.663, d4, None),
        (0.0, 3.0, None),  # 5
        (14.042, 6.062, 1.5817),
        (-172.056, 4.309, None),
        (-56.509, 2.873, 1.84666),
        (552.544, d9, None),
        (27.467, 2.0, 1.7552),  # 10
        (23.602, d11, None),  # 11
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

"""Zoom lens, 4 elements, 23.2 to 87.75 mm, f/5.65 to 10.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (2.846, 8.555, 6.995379),
    2: (10.634, 1.684, 36.879574),
    3: (11.617, 0.547, 52.40648),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.0010529281, -2.3799957e-05, -3.2454137e-06, 7.0068618e-07, -5.0290059e-08),
    7: (0.0, 0.00027910296, -3.3723934e-05, 3.2875243e-06, -1.5975363e-07, 3.1600858e-09),
    8: (-11.1025, -0.0011100734, 7.674259e-06, 3.7649214e-07, -9.6705926e-09, 7.042777e-11),
    9: (0.0, -0.00069009201, 1.0826764e-05, -9.3447054e-08, 3.611333e-10, -3.2082971e-13),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-32.382, 0.8, 1.80518),  # 1
        (-64.462, 0.1, None),
        (11.767, 2.5, 1.48749),
        (98.066, d4, None),
        (0.0, 1.116, None),  # 5
        (-12.92, 5.0, 1.48749),
        (-5.954, d7, None),
        (-12.374, 0.9, 1.5168),
        (19.084, d9, None),  # 9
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

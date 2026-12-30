"""Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.73 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (10.621, 1.0, 2.023732),
    2: (5.34, 3.398, 2.035675),
    3: (1.5, 6.919, 1.995388),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00035342, 7.1258e-07, 3.3647e-07),
    14: (0.0, -0.00023473, 4.3912e-06, 1.0409e-07),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (14.718, 0.65, 1.7545),  # 1
        (6.639, 1.307, None),
        (11.594, 1.4, 1.5251),
        (5.294, 1.465, None),
        (6.937, 1.858, 1.84759),  # 5
        (10.034, d6, None),
        (0.0, 1.5, None),
        (6.969, 2.905, 1.85),
        (-11.743, 0.21, None),
        (-8.399, 1.855, 1.72131),  # 10
        (5.522, 0.4, None),
        (11.032, 2.012, 1.7545),
        (-21.657, d13, None),
        (8.536, 3.241, 1.5251),
        (29.006, 0.676, None),  # 15
        (0.0, 3.4, 1.54426),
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

"""US10126523B2/embodiment-5: zoom lens, 12 elements, 4.08 to 19.29 mm, f/3.6 to 6.26. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d13, d16, d21, d24
    1: (4.08, 3.6, 0.3, 4.5, 4.79, 2.57, 1.42),
    2: (9.03, 4.9, 3.21, 2.36, 1.98, 2.22, 3.81),
    3: (19.29, 6.26, 6.12, 0.3, 0.1, 0.87, 6.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -4.13629e-04, -1.2679e-05, 4.68697e-07),
    9: (0.0, 1.38303e-03, 0.0, 0.0),
    10: (0.0, -7.16577e-04, -1.56674e-04, 3.93776e-05),
    14: (0.0, -6.51136e-04, -5.94288e-05, 8.68068e-06),
    17: (0.0, -2.22823e-04, 1.6366e-05, -6.21344e-07),
    24: (0.0, 6.40087e-04, 6.4157e-05, -6.52481e-06),
}  # fmt: skip


def rows(d8, d13, d16, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.169, 0.3, (2.00069, 25.5)),  # 1
        (5.763, 0.9, None),
        (0.0, 5.0, (2.001, 29.1)),
        (0.0, 0.1, None),
        (9.18, 0.9, (1.53775, 74.7)),  # 5
        (42.587, 0.1, None),
        (14.0, 1.3, (1.6779, 54.9)),
        (-9.667, d8, None),
        (-6.69, 0.3, (1.85135, 40.1)),
        (6.414, 0.21, None),  # 10
        (47.577, 0.3, (1.883, 40.8)),
        (5.429, 0.8, (1.89286, 20.4)),
        (-80.039, d13, None),
        (8.493, 0.8, (1.4971, 81.6)),
        (-1920.83, 0.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (8.745, 2.1, (1.55332, 71.7)),
        (-14.272, 2.56, None),
        (10.759, 2.5, (1.497, 81.5)),
        (-4.822, 0.3, (2.00272, 19.3)),  # 20
        (-10.591, d21, None),
        (-14.936, 1.7, (1.76182, 26.5)),
        (-4.073, 0.3, (1.85135, 40.1)),
        (20.586, d24, None),
        (0.0, 0.25, (1.51633, 64.1)),  # 25
        (0.0, 0.5, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
print(json.dumps(out))

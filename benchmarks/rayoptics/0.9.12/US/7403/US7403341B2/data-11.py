"""US7403341B2/data-11: zoom lens, 4 elements, 5.909 to 17.11 mm, f/3.35 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d4, d8
    1: (5.909, 3.35, 12.46, 8.4),
    2: (11.818, 4.57, 4.1, 13.1),
    3: (17.11, 5.67, 1.51, 17.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.835, 6.72372e-04, -8.32895e-06, 1.03527e-07, 0.0),
    6: (-0.825, 1.18328e-03, 1.04436e-04, -8.4112e-06, 8.39173e-07),
    8: (0.0, 2.25904e-03, 2.54243e-04, -2.28439e-05, 4.60983e-06),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.974, 1.0, (1.7432, 49.34)),  # 1
        (4.359, 1.59, None),
        (6.938, 1.83, (2.0033, 28.27)),
        (11.039, d4, None),
        (0.0, -0.5, None),  # 5
        (4.141, 3.59, (1.497, 81.61)),
        (-7.008, 1.53, (1.68893, 31.08)),
        (-35.323, d8, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 10
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.6, None),  # 12: stop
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
print(json.dumps(out))

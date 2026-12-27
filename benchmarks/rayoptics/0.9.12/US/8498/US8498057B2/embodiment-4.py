"""US8498057B2/embodiment-4: zoom lens, 6 elements, 4.7 to 22.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12, d16; F/4 is assumed, no result depends on it
    1: (4.7, 4.0, 16.697, 2.88, 3.624, 0.593297),
    2: (10.3, 4.0, 5.676, 9.811, 2.943, 0.594546),
    3: (22.7, 4.0, 0.495, 22.866, 1.8, 0.604299),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.862e-06, -6.802e-06, 5.711e-07, -1.073e-08),
    4: (0.0, -2.916e-04, -6.262e-06, 4.845e-07, -1.338e-08),
    9: (0.0, -1.23e-03, 7.415e-05, -3.317e-05, 2.221e-06),
    10: (0.0, 2.382e-04, 3.256e-04, -8.919e-05, 7.581e-06),
    11: (0.0, 2.032e-04, 8.979e-06, -1.514e-07, 2.612e-09),
    12: (0.0, 6.549e-04, -1.586e-05, 9.629e-07, -1.67e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-139.334, 0.7, (1.72916, 54.7)),  # 1
        (6.776, 1.679, None),
        (13.147, 2.029, (1.6355, 23.9)),
        (44.81, d4, None),
        (0.0, 0.55, None),  # 5: stop
        (5.868, 2.462, (1.883, 40.8)),
        (-22.871, 0.6, (1.94594, 18)),
        (31.952, 0.1, None),
        (6.4, 1.0, (1.60641, 27.2)),
        (3.732, d10, None),  # 10
        (64.025, 1.78, (1.54358, 55.7)),
        (-11.511, d12, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))

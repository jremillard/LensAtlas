"""US9423599B2/example-6: zoom lens, 10 elements, 1 to 1.64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 120.472
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d8, d20, d22; F/4 is assumed, no result depends on it
    1: (1.0, 4.0, 1.411, 1.054, 0.083, 1.49, 0.000147),
    2: (1.34, 4.0, 0.653, 0.968, 0.212, 1.718, 0.000738),
    3: (1.64, 4.0, 0.307, 0.753, 0.35, 1.86, 0.000508),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    1: (0.88547, 4.82221e-01, 8.8772e-02, -6.30184e-01, 4.33252e-01, -2.95186e-01, 8.01222e-01, -9.98347e-01, 4.77611e-01, -7.35872e-02, 1.82774e-01, -3.03054e-01, 1.7686e-01, -3.60216e-02),
    2: (4.28004, 4.71871e-01, -1.32657e-02, -1.86318e-01, -4.54146e-01, 1.24011e+00, -1.14556e+00, 8.54298e-01, -2.75941e+00, 6.0507e+00, -5.64921e+00, 1.63871e+00, 6.21237e-01, -3.47704e-01),
}  # fmt: skip


def rows(d4, d6, d8, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1.951, 0.213, (1.491, 57.58)),  # 1: stop
        (-2.863, 0.607, None),
        (-4.478, 0.077, (1.5163, 64.14)),
        (1.349, d4, None),
        (2.444, 0.233, (1.834, 37.16)),  # 5
        (-103.668, d6, None),
        (1.232, 0.233, (1.6516, 58.55)),
        (-13.925, d8, None),
        (-4.259, 0.047, (1.5407, 47.23)),
        (0.841, 0.042, None),  # 10
        (1.56, 0.137, (1.7725, 49.6)),
        (-4.448, 0.025, None),
        (-1.75, 0.047, (1.7847, 25.68)),
        (1.555, 0.053, None),
        (1.32, 0.361, (1.4875, 70.23)),  # 15
        (2.713, 0.117, None),
        (221.972, 0.114, (1.7725, 49.6)),
        (-1.973, 0.009, None),
        (4.724, 0.125, (1.713, 53.87)),
        (-3.227, d20, None),  # 20
        (0.0, 0.045, (1.4875, 70.23)),
        (0.0, d22, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = OBJECT_DISTANCE
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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

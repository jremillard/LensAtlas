"""US9772477B2/example-1: zoom lens, 12 elements, 1 to 1.2 mm, f/1.51 to 1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d20, d24
    1: (1.0, 1.51, 0.3756, 0.8111, 0.0866, 0.0223, -0.010797),
    2: (1.13, 1.62, 0.1984, 0.6681, 0.2642, 0.165, -0.013913),
    3: (1.2, 1.71, 0.1214, 0.5827, 0.3573, 0.2342, -0.015681),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    5: (0.0, 3.3816672e-03, 2.3045639e-01, -7.5055326e-02, 2.8479138e-01, -5.8383875e+00, 4.4903549e+01, -1.9316556e+02, 5.4538148e+02, -1.0878443e+03, 1.5695423e+03, -1.6142971e+03, 1.1189478e+03, -4.6348912e+02, 8.5442528e+01),
    6: (0.0, 7.3593434e-03, 1.3462782e-01, -1.7301691e-01, -1.9597633e-01, 7.263626e+00, -4.5426413e+01, 1.6645795e+02, -4.2693156e+02, 8.0270043e+02, -1.1003679e+03, 1.0598266e+03, -6.7344018e+02, 2.5299006e+02, -4.2907938e+01),
    14: (0.0, 0.0, 6.9248565e-02, -2.8275927e-02, -3.339913e+00, 1.7465848e+00, 8.3781416e+00, -5.7857765e+00, -4.9916561e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, 2.220988e-01, 3.3733114e-01, -3.9261172e+00, -4.55948e-01, 1.2994305e+01, -9.0275389e-01, -1.7301359e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2.2202, 0.0783, (1.62299, 58.12)),  # 1: stop
        (0.9442, 0.5033, None),
        (-2.8876, 0.0661, (1.497, 81.61)),
        (2.1235, 0.1356, None),
        (18.2662, 0.1713, (1.53158, 55.08)),  # 5
        (-51.8224, d6, None),
        (3.5354, 0.2355, (1.8061, 33.27)),
        (-5.7521, 0.0098, None),
        (2.3895, 0.4181, (1.834, 37.16)),
        (-1.7168, 0.0661, (1.80518, 25.42)),  # 10
        (9.3623, d11, None),
        (1.7021, 0.1606, (1.48749, 70.44)),
        (-10.2828, d13, None),
        (4.6877, 0.0636, (1.68893, 31.08)),
        (1.0666, 0.2976, None),  # 15
        (-0.7477, 0.0519, (1.74077, 27.79)),
        (3.586, 0.3304, (1.497, 81.61)),
        (-0.9872, 0.0098, None),
        (45.1162, 0.3118, (1.717, 47.93)),
        (-1.3328, d20, None),  # 20
        (3.8792, 0.2085, (1.83481, 42.72)),
        (-5.2105, 0.3967, None),
        (0.0, 1.4107, (1.51633, 64.14)),
        (0.0, d24, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))

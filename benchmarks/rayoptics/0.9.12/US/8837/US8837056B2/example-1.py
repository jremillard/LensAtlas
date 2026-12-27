"""US8837056B2/example-1: zoom lens, 13 elements, 1 to 3.62 mm, f/4.64 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d16, d18, d23
    1: (1.0, 4.64, 0.321, 0.307, 0.2, 0.115, 0.320669),
    2: (1.91, 5.4, 0.605, 0.143, 0.192, 0.122, 0.507518),
    3: (3.62, 6.49, 0.793, 0.027, 0.258, 0.057, 0.921839),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-1.0, -7.41237e-01, -3.10429e+01, 1.32468e+04, 8.96268e+03),
    18: (-1.0, 2.12773e+00, 9.44297e+01, 4.03824e+03, 2.78726e+05),
    19: (-1.0, 4.32488e+01, -2.6048e+03, 5.69705e+04, 2.78726e+05),
    20: (-1.0, 4.4336e+01, -2.77038e+03, 7.06497e+04, -2.78726e+05),
}  # fmt: skip


def rows(d5, d10, d16, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.677, 0.027, (1.9108, 35.25)),  # 1
        (0.94, 0.11, (1.497, 81.61)),
        (-1.868, 0.004, None),
        (0.888, 0.043, (1.4875, 70.44)),
        (1.359, d5, None),  # 5
        (-3.649, 0.02, (1.8061, 40.73)),
        (0.22, 0.06, (1.8467, 23.78)),
        (0.965, 0.03, None),
        (-0.619, 0.016, (1.9108, 35.25)),
        (7.532, d10, None),  # 10
        (0.0, 0.018, None),  # 11: stop
        (1.137, 0.041, (1.9108, 35.25)),
        (-1.033, 0.005, None),
        (0.492, 0.057, (1.497, 81.61)),
        (-0.619, 0.015, (1.8467, 23.78)),  # 15
        (2.535, d16, None),
        (0.913, 0.043, (1.4971, 81.56)),
        (-0.779, d18, None),
        (-1.183, 0.016, (1.592, 67.02)),
        (0.456, 0.294, None),  # 20
        (0.496, 0.111, (1.6034, 38.01)),
        (-0.468, 0.018, (1.8348, 42.72)),
        (1.826, d23, None),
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

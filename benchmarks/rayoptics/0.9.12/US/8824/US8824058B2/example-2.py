"""US8824058B2/example-2: zoom lens, 8 elements, 3.36 to 8.39 mm, f/1.82 to 3.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d9, d17
    1: (3.36, 1.82, 8.77, 8.58, 1.0),
    2: (8.39, 3.18, 2.45, 1.94, 7.64),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, -1.84518151e-04, 9.11020231e-04, 4.36869407e-05, -9.99470488e-06, -4.77789164e-07, 3.77729589e-08, 7.69951469e-09, 1.57751409e-09, -1.53152663e-10, -1.25879264e-11, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.34452536e-03, 1.50433453e-03, -1.88326554e-05, -1.02662481e-05, -1.12222737e-06, -8.06437604e-08, 1.03269414e-09, 1.07327708e-09, 1.29361362e-10, 3.43709353e-12, 0.0, 0.0, 0.0, 0.0),
    10: (0.86689146, 6.38886087e-04, -1.72624605e-04, 1.56425637e-04, -1.72640984e-05, -1.1522955e-06, 4.72324927e-08, 6.56977631e-08, -6.88442793e-09, -2.38022413e-10, -3.22383884e-11, 1.02907272e-12, 5.19740494e-13, -1.83177171e-13, -1.74412406e-16),
    11: (-3.34761165, 8.63959607e-04, 4.82943361e-04, 1.17579182e-04, 1.95121845e-05, -7.32560718e-06, 1.36463243e-06, -6.02693745e-08, -3.6157844e-10, -1.02638686e-10, -6.75284248e-12, 3.06525203e-12, 2.84165637e-12, -4.24793926e-13, 5.14814396e-14),
}  # fmt: skip


def rows(d8, d9, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (12.0, 0.85, (1.83481, 42.7)),  # 1
        (7.7547, 3.0, None),
        (333.8853, 2.4, (1.53389, 56)),
        (-188.2116, 2.26, None),
        (-111.2925, 0.7, (1.883, 40.8)),  # 5
        (5.9612, 1.45, None),
        (7.9606, 1.85, (1.92286, 18.9)),
        (15.3951, d8, None),
        (0.0, d9, None),  # 9: stop
        (14.879, 2.0, (1.53389, 56)),  # 10
        (-27.1649, 0.47, None),
        (11.7962, 4.3, (1.618, 63.3)),
        (-9.3009, 0.1, None),
        (-72.9131, 0.7, (1.84666, 23.8)),
        (7.0342, 0.75, None),  # 15
        (18.7928, 2.2, (1.58144, 40.8)),
        (-14.1574, d17, None),
        (0.0, 1.01, (1.51633, 64.1)),
        (0.0, 6.82, None),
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
print(json.dumps(out))

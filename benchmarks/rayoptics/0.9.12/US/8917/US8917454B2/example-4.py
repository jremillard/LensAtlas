"""US8917454B2/example-4: zoom lens, 5 elements, 6.9 to 19.52 mm, f/3.93 to 6.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (6.9, 3.93, 15.33, 8.33),
    2: (19.52, 6.55, 1.12, 20.58),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-10.9019876, 2.3283676e-03, 2.7428986e-03, -1.3502676e-04, -1.855253e-04, 3.8569484e-05, -2.906901e-06, -6.4751287e-08, 4.8487798e-08, -6.0302197e-09, 2.2558591e-10),
    2: (0.119439, 3.4022532e-03, 3.7297971e-03, -1.0396162e-03, 5.5289941e-04, -1.3489087e-04, -1.254561e-06, 2.8789255e-06, 1.0350011e-07, -2.9037285e-08, -7.7561063e-09),
    3: (0.2841888, 1.2065872e-04, -4.8507108e-04, 1.0928149e-05, 5.0455929e-06, -1.0756927e-06, -1.5939976e-06, 1.0739339e-07, 3.6806068e-08, 0.0, 0.0),
    4: (-0.3265971, -6.9519228e-04, -2.0784348e-05, -5.7245186e-04, 1.6187626e-04, -2.8483954e-05, 2.5837546e-06, -1.7783149e-07, -8.4141652e-09, 2.1024668e-09, 1.4432385e-09),
    6: (-10.9999908, -4.3200052e-04, 2.8595637e-03, -8.4684731e-04, 1.1431224e-04, 1.5203758e-08, -7.9369744e-07, -2.597387e-06, 6.2278844e-07, 0.0, 0.0),
    8: (5.888774, 3.6008318e-03, -5.9959424e-03, 3.1600517e-03, -3.821061e-04, -1.7769514e-04, -2.1218006e-06, 2.7972846e-05, -4.550983e-06, 0.0, 0.0),
    9: (-7.1954444, 3.3077721e-03, -4.1002248e-03, 2.7712878e-03, -4.5136445e-04, -1.1089853e-04, 1.2886733e-05, 1.1016579e-05, -1.86654e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (144.0325, 1.1, (1.53389, 56)),  # 1
        (5.6, 3.0, None),
        (7.9801, 1.55, (1.63355, 23.6)),
        (8.9318, d4, None),
        (0.0, 0.44, None),  # 5: stop
        (8.3631, 1.3, (1.53389, 56)),
        (-1633.0529, 2.0, None),
        (110.5807, 0.8, (1.63355, 23.6)),
        (8.9873, 0.4, None),
        (32.2904, 1.5, (1.53389, 56)),  # 10
        (-7.1849, d11, None),
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 6.98, None),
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

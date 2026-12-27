"""US9939621B2/example-5: zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d6, d13, d15, d17
    1: (10.3, 3.56, 18.352, 1.6, 5.209, 13.294953),
    2: (18.707, 3.56, 7.209, 6.675, 7.356, 13.293148),
    3: (29.1, 3.56, 2.442, 12.11, 10.609, 13.287564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.701e-06, 3.172e-06, -2.105e-08, 0.0),
    4: (0.0, -3.719e-06, 3.592e-06, -2.523e-09, -2.835e-10),
    7: (0.0, -8.356e-05, -4.804e-08, 3.953e-08, -1.452e-09),
    14: (0.0, 5.37e-04, -1.971e-05, 5.561e-07, -1.276e-08),
    15: (0.0, 7.313e-04, -1.349e-05, 7.835e-08, 0.0),
    16: (0.0, 9.44e-05, 2.643e-06, -5.709e-08, 2.373e-10),
    17: (0.0, 1.188e-04, 1.67e-06, -2.423e-08, -1.067e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.142, 0.8, (1.603, 65.44)),  # 1
        (9.905, 2.982, None),
        (210.317, 1.0, (1.623, 58.163)),
        (14.471, 0.351, None),
        (11.109, 2.232, (2.001, 25.455)),  # 5
        (15.535, d6, None),
        (12.853, 0.8, (1.689, 31.16)),
        (9.651, 2.483, (1.498, 82.57)),
        (-25.272, 1.5, None),
        (0.0, 2.982, None),  # 10: stop
        (38.663, 2.959, (1.498, 82.57)),
        (-7.387, 0.8, (1.583, 46.422)),
        (-18.053, d13, None),
        (62.59, 0.8, (1.623, 58.163)),
        (11.5, d15, None),  # 15
        (-30.304, 2.9, (1.583, 59.46)),
        (-11.634, d17, None),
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

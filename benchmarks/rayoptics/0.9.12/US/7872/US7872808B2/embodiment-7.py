"""US7872808B2/embodiment-7: zoom lens, 6 elements, 5 to 29.5 mm, f/2.62 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d3, d7, d12, d14
    1: (5.0, 2.62, 1.56, 22.1, 8.09, 1.620407),
    2: (12.07, 3.42, 12.04, 9.57, 11.56, 1.620373),
    3: (29.5, 5.8, 12.71, 1.87, 21.75, 1.615197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (20.553, -2.2195e-06, 6.34133e-09, -1.08278e-09, 2.44925e-12),
    4: (-17.1421, -3.19288e-04, 4.027e-06, -1.65249e-08, -5.50482e-11),
    5: (-0.960144, -4.32507e-04, 2.41405e-05, -4.52161e-07, 1.4133e-09),
    6: (-0.874539, -1.42379e-04, 6.94853e-06, 1.71842e-08, 0.0),
    7: (1.63677, -4.10464e-04, 6.07671e-06, 2.90225e-08, 6.97009e-10),
    9: (-0.177231, 8.18911e-05, -6.95549e-06, 1.18829e-06, -1.59233e-07),
    12: (1.34892, 2.21595e-03, 3.26756e-04, -3.58921e-05, 9.31966e-06),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.84, 2.92, (1.8352, 53)),  # 1
        (-242.802, 0.05, (1.62524, 25.2)),
        (58.806, d3, None),
        (17.056, 0.8, (1.975, 39.5)),
        (4.508, 2.33, None),  # 5
        (10.73, 1.93, (2.2326, 16.9)),
        (16.666, d7, None),
        (0.0, -1.1, None),  # 8: stop
        (4.036, 2.84, (1.56907, 71.3)),
        (-21.96, 0.1, None),  # 10
        (16.48, 0.5, (1.82114, 24.1)),
        (5.888, d12, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d14, None),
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

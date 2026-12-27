"""US7502172B2/example-5: zoom lens, 7 elements, 6.6 to 18.6 mm, f/3.3 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.6, 3.3, 13.06, 2.77, 2.49),
    2: (10.9, 4.3, 6.49, 6.6, 2.36),
    3: (18.6, 6.0, 2.09, 12.69, 2.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.2713, 4.6281e-04, 7.966e-06, -5.0117e-07, 1.1488e-08),
    2: (-14.3023, 4.3131e-04, 2.0709e-05, -1.5374e-06, 2.6027e-08),
    3: (-2.293, 8.4979e-04, -6.242e-05, 6.2228e-06, 0.0),
    11: (-13.6395, -7.9925e-04, -2.1441e-05, 1.4054e-06, -2.0937e-08),
    13: (2.6268, 1.1029e-03, 8.6287e-05, -2.4783e-06, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-16.49, 0.9, (1.497, 81.54)),  # 1
        (17.47, d2, None),
        (5.89, 1.31, (1.8061, 40.92)),
        (-48.57, 0.1, None),
        (0.0, 0.38, None),  # 5: stop
        (7.66, 1.47, (1.8061, 40.92)),
        (-12.35, 0.01, (1.56384, 60.67)),
        (-12.35, 0.6, (1.80518, 25.42)),
        (3.3, d9, None),
        (40.76, 2.22, (1.52542, 55.78)),  # 10
        (-10.8, d11, None),
        (-34.89, 0.9, (1.52542, 55.78)),
        (-11.57, 0.25, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.23, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.36, None),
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

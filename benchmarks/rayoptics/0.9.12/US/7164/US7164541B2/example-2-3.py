"""US7164541B2/example-2-3: zoom lens, 12 elements, 4.95 to 14.85 mm, f/2.97 to 4.13. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d11, d19, d23; F/4 is assumed, no result depends on it
    1: (4.95, 2.97, 1.2, 14.83, 6.5, 2.0, 0.98463),
    2: (9.9, 4.0, 11.64, 4.39, 3.76, 4.74, 0.997123),
    3: (14.85, 4.13, 15.03, 1.0, 1.0, 7.49, 1.022479),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.68143e-05, -5.7879e-07, 3.43461e-09, -1.26775e-11),
    12: (0.0, -5.90244e-05, -2.26307e-08, 3.99618e-08, -1.41064e-09),
    19: (0.0, 4.1589e-04, 6.31024e-06, -1.6099e-07, 9.6189e-09),
    20: (0.0, -4.83239e-05, 4.24081e-06, -3.49807e-07, 8.93436e-09),
}  # fmt: skip


def rows(d5, d10, d11, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (340.249, 1.4, (1.84666, 23.78)),  # 1
        (84.506, 4.0, (1.7725, 49.62)),
        (-2061.0, 0.1, None),
        (32.281, 5.67, (1.60311, 60.69)),
        (103.0, d5, None),  # 5
        (62.385, 1.0, (1.744, 44.9)),
        (6.72, 5.73, None),
        (-14.335, 2.0, (1.60311, 60.69)),
        (10.105, 5.07, (1.7495, 35.04)),
        (-39.048, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (9.406, 2.68, (1.744, 44.9)),
        (34.332, 0.36, None),
        (13.923, 0.8, (1.7552, 27.53)),
        (7.23, 5.0, (1.48749, 70.44)),  # 15
        (-9.214, 0.8, (1.6727, 32.17)),
        (28.99, 0.25, None),
        (20.97, 2.2, (1.60311, 60.69)),
        (-25.0, d19, None),
        (34.3, 2.0, (1.48749, 70.44)),  # 20
        (44.91, 3.16, None),
        (0.0, 3.26, (1.5168, 64.2)),
        (0.0, d23, None),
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

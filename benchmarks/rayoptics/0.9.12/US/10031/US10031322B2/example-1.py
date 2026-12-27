"""US10031322B2/example-1: zoom lens, 9 elements, 4.59 to 13.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d5, d8, d13, d15; F/4 is assumed, no result depends on it
    1: (4.59, 4.0, 12.93741, 2.61607, 1.09671, 1.00016),
    2: (8.95, 4.0, 5.34873, 2.85689, 5.22639, 4.21405),
    3: (13.23, 4.0, 2.0, 0.5, 10.38165, 4.71724),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0195, 5.4111e-04, 2.1984e-08, 4.5957e-07, -1.0754e-08),
    7: (5.8821, -2.7575e-04, 5.8194e-06, -7.9649e-07, 3.4848e-08),
    15: (-3.6043, 2.615e-03, -8.5623e-06, -2.8972e-06, 1.5174e-07),
    17: (0.8882, 1.114e-03, -8.5962e-06, 3.9677e-07, 3.1086e-08),
}  # fmt: skip


def rows(d5, d8, d13, d15):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-26.8147, 3.8, (1.734, 51.47)),  # 1
        (0.0, 3.2, (1.734, 51.47)),
        (6.2254, 1.7202, None),
        (424.9864, 2.4297, (1.84666, 23.78)),
        (-48.1247, d5, None),  # 5
        (0.0, 0.5, None),  # 6: stop
        (17.8731, 2.0, (1.58913, 61.26)),
        (-16.6911, d8, None),
        (7.9903, 6.2379, (1.48749, 70.23)),
        (-14.7007, 0.8488, (1.84666, 23.78)),  # 10
        (7.0178, 1.1903, None),
        (11.2307, 1.6307, (1.84666, 23.78)),
        (-24.54, d13, None),
        (18.1763, 0.5, (1.84666, 23.78)),
        (5.911, d15, None),  # 15
        (14.1876, 3.0, (1.58913, 61.26)),
        (-7.1178, 0.5006, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 1.8, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.1914, None),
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

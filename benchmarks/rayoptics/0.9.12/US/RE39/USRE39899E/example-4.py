"""USRE39899E/example-4: zoom lens, 8 elements, 3.144 to 9.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d2, d7, d8, d13, d15; F/4 is assumed, no result depends on it
    1: (3.144, 4.0, 0.56, 4.78, 3.73, 1.29, 2.838604),
    2: (5.518, 4.0, 3.27, 2.27, 2.4, 2.16, 3.284047),
    3: (9.07, 4.0, 4.59, 0.74, 0.53, 2.95, 4.393608),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.218, -1.70776e-03, 3.80242e-06, 6.65158e-07, -2.95559e-08),
    14: (0.0, -5.91729e-04, -4.46239e-05, 1.89881e-05, 0.0),
}  # fmt: skip


def rows(d2, d7, d8, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (9.466, 2.06, (1.48749, 70.23)),  # 1
        (325.991, d2, None),
        (19.366, 0.48, (1.84666, 23.78)),
        (3.135, 1.51, None),
        (-7.92, 0.46, (1.48749, 70.23)),  # 5
        (4.42, 1.49, (1.84666, 23.78)),
        (241.864, d7, None),
        (0.0, d8, None),  # 8: stop
        (4.925, 1.91, (1.56384, 60.67)),
        (-9.657, 0.07, None),  # 10
        (4.433, 1.64, (1.7725, 49.6)),
        (147.741, 0.4, (1.84666, 23.78)),
        (2.588, d13, None),
        (5.552, 1.4, (1.56384, 60.67)),
        (-26.965, d15, None),  # 15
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

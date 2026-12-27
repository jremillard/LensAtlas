"""US7502172B2/example-7: zoom lens, 7 elements, 6.5 to 18.6 mm, f/3.3 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.5, 3.3, 13.21, 2.66, 2.38),
    2: (10.7, 4.3, 7.02, 6.58, 1.85),
    3: (18.6, 6.0, 1.98, 12.06, 2.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.7516, 1.2358e-05, 1.6437e-05, -2.308e-07, -6.527e-10),
    2: (4.2647, -2.3091e-04, 9.5848e-06, 7.535e-07, -2.5412e-08),
    3: (-1.8544, 7.5794e-04, -3.3738e-05, 0.0, 0.0),
    11: (-0.9391, -8.6045e-05, 1.9294e-06, -1.2024e-06, 4.1048e-08),
    12: (0.0, -1.9309e-03, 3.2847e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-14.12, 0.9, (1.497, 81.54)),  # 1
        (21.36, d2, None),
        (5.06, 1.34, (1.8061, 40.92)),
        (-28.73, 0.1, None),
        (0.0, 0.21, None),  # 5: stop
        (9.71, 1.33, (1.8044, 39.59)),
        (-9.9, 0.01, (1.56384, 60.67)),
        (-9.9, 0.6, (1.80518, 25.42)),
        (3.06, d9, None),
        (-61.52, 2.35, (1.52542, 55.78)),  # 10
        (-6.61, d11, None),
        (-11.51, 1.0, (1.52542, 55.78)),
        (-8.59, 0.13, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.2, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.42, None),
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

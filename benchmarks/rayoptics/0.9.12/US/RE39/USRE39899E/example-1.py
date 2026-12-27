"""USRE39899E/example-1: zoom lens, 10 elements, 3.643 to 10.42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d11, d17, d19; F/4 is assumed, no result depends on it
    1: (3.643, 4.0, 0.64, 4.43, 3.24, 1.61, 3.435592),
    2: (6.31, 4.0, 2.95, 2.13, 2.25, 2.3, 3.731477),
    3: (10.42, 4.0, 4.22, 0.86, 0.62, 3.55, 4.11009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.218, -3.12469e-03, -2.0058e-04, 0.0, -3.98934e-06),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (123.446, 0.79, (1.84666, 23.78)),  # 1
        (26.028, 2.63, (1.48749, 70.23)),
        (-37.648, 0.12, None),
        (9.745, 2.16, (1.6968, 55.53)),
        (41.109, d5, None),  # 5
        (49.306, 0.56, (1.7725, 49.6)),
        (3.668, 1.97, None),
        (-6.439, 0.56, (1.48749, 70.21)),
        (7.824, 1.19, (1.84666, 23.78)),
        (-92.465, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (7.726, 1.29, (1.58913, 61.18)),
        (-15.28, 0.1, None),
        (5.743, 1.73, (1.72916, 54.68)),
        (-8.215, 0.2, None),  # 15
        (17.851, 0.46, (1.84666, 23.78)),
        (2.797, d17, None),
        (6.406, 1.07, (1.72916, 54.68)),
        (21.794, d19, None),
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

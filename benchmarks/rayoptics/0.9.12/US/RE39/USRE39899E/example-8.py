"""USRE39899E/example-8: zoom lens, 9 elements, 4.093 to 11.875 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d4, d9, d10, d15, d17; F/4 is assumed, no result depends on it
    1: (4.093, 4.0, 0.63, 7.87, 4.43, 1.26, 4.526978),
    2: (7.041, 4.0, 4.63, 3.87, 2.75, 2.05, 5.413909),
    3: (11.875, 4.0, 7.56, 0.94, 0.84, 2.48, 6.901361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.74324e-04, 2.42146e-05, 2.49585e-06, -1.17216e-07),
    16: (0.0, -6.18094e-04, -7.96643e-05, -1.16593e-06, -6.32501e-07),
}  # fmt: skip


def rows(d4, d9, d10, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.108, 0.94, (1.84666, 23.78)),  # 1
        (12.307, 0.14, None),
        (12.753, 3.1, (1.7725, 49.6)),
        (122.843, d4, None),
        (26.311, 0.63, (1.7725, 49.6)),  # 5
        (4.431, 2.94, None),
        (-26.32, 0.59, (1.5725, 57.74)),
        (4.874, 2.27, (1.801, 34.97)),
        (32.145, d9, None),
        (0.0, d10, None),  # 10: stop
        (8.399, 1.78, (1.58913, 61.3)),
        (-20.918, 0.13, None),
        (10.353, 3.13, (1.7725, 49.6)),
        (-5.691, 0.56, (1.68893, 31.07)),
        (4.778, d15, None),  # 15
        (8.696, 3.13, (1.58913, 61.3)),
        (-16.508, d17, None),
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

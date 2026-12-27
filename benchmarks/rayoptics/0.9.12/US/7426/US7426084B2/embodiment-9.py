"""US7426084B2/embodiment-9: zoom lens, 9 elements, 5.73 to 22.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d2, d10, d16, d19, d21; F/4 is assumed, no result depends on it
    1: (5.73, 4.0, 0.8, 18.44, 6.38, 4.13, 1.1148),
    2: (13.76, 4.0, 9.5, 8.755, 18.235, 1.835, 1.063968),
    3: (22.85, 4.0, 11.33, 1.4, 26.82, 0.781, 1.112015),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -9.49e-05, -1.73e-06, 1.36e-07, -3.68e-09),
    14: (0.0, -3e-04, -6.37e-06, -1e-06, 9.39e-08),
    17: (0.0, 1.94e-05, 6.71e-06, -3.42e-07, 6.21e-09),
}  # fmt: skip


def rows(d2, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.527, 3.22, (1.72916, 54.7)),  # 1
        (906.538, d2, None),
        (37.78, 1.0, (1.834, 37.3)),
        (7.193, 4.68, None),
        (0.0, 11.0, (1.58913, 61.3)),  # 5
        (0.0, 1.05, None),
        (-21.97, 0.8, (1.8047, 41)),
        (31.346, 0.79, None),
        (93.774, 2.3, (1.84666, 23.8)),
        (-17.204, d10, None),  # 10: stop
        (0.0, 0.9, None),
        (8.134, 1.8, (1.72916, 54.7)),
        (73.79, 1.62, None),
        (8.668, 1.9, (1.66547, 55.2)),
        (-105.445, 0.7, (1.84666, 23.8)),  # 15
        (5.355, d16, None),
        (12.625, 1.35, (1.66547, 55.2)),
        (22.184, 1.55, (1.7552, 27.5)),
        (-75.17, d19, None),
        (0.0, 2.1, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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

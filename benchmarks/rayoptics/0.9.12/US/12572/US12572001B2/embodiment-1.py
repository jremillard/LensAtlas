"""US12572001B2/embodiment-1: zoom lens, 14 elements, 15.45 to 29.15 mm, f/4.6 to 6.32. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d19, d22, d24
    1: (15.45, 4.6, 25.18, 2.67, 7.82, 1.2),
    2: (20.34, 5.25, 13.47, 3.3, 7.19, 7.49),
    3: (29.15, 6.32, 1.21, 5.13, 5.36, 16.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -7.50939e-05, 6.59902e-07, -4.44635e-09, 1.37303e-11),
    24: (0.0, -3.0953e-05, 4.44991e-07, -1.75524e-09, 4.5172e-12),
}  # fmt: skip


def rows(d8, d19, d22, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.932, 1.8, (2.001, 29.1)),  # 1
        (19.277, 7.27, None),
        (81.393, 1.4, (1.84943, 42.6)),
        (20.862, 6.78, None),
        (-32.534, 1.3, (1.497, 81.5)),  # 5
        (39.245, 0.34, None),
        (36.818, 6.92, (1.78582, 36.7)),
        (-45.455, d8, None),
        (46.667, 1.8, (1.60738, 56.8)),
        (0.0, 3.0, None),  # 10
        (0.0, 3.0, None),  # 11: stop
        (88.981, 1.0, (1.804, 46.5)),
        (19.604, 2.53, (1.713, 53.9)),
        (-123.595, 2.0, None),
        (16.661, 2.78, (1.51633, 64.1)),  # 15
        (47.619, 4.87, None),
        (34.51, 1.0, (1.90043, 37.4)),
        (11.58, 5.34, (1.497, 81.5)),
        (-36.852, d19, None),
        (-26.584, 3.17, (1.7725, 49.6)),  # 20
        (-13.0, 1.1, (1.85107, 36.9)),
        (-225.385, d22, None),
        (-50.0, 3.0, (1.5311, 55.9)),
        (-34.796, d24, None),
        (-157.498, 4.5, (1.79008, 48.6)),  # 25
        (-45.0, 13.5, None),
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

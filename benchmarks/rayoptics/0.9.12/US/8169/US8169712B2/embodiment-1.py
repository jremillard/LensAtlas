"""US8169712B2/embodiment-1: zoom lens, 13 elements, 4.91 to 111.02 mm, f/2.8 to 5.91. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d12, d20, d23, d27
    1: (4.91, 2.8, 0.7, 31.56, 10.6, 4.18, 0.415056),
    2: (25.0, 3.82, 19.78, 9.34, 16.32, 10.96, 0.419926),
    3: (111.02, 5.91, 29.77, 1.5, 41.57, 3.2, 0.391548),
}

ASPHERES = {  # surface: K, A4
    14: (-0.0145836, -5.1425e-05),
}  # fmt: skip


def rows(d5, d12, d20, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.506, 1.0, (1.92286, 20.9)),  # 1
        (34.536, 5.16, (1.497, 81.6)),
        (-233.84, 0.15, None),
        (30.774, 2.47, (1.60311, 60.7)),
        (62.692, d5, None),  # 5
        (62.692, 0.8, (1.90366, 31.3)),
        (7.522, 4.88, None),
        (-21.836, 1.0, (1.7725, 49.6)),
        (90.485, 0.1, None),
        (16.965, 2.16, (1.94595, 18)),  # 10
        (-126.186, 0.8, (1.83481, 42.7)),
        (32.276, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (9.11, 1.94, (1.8047, 40.9)),
        (300.0, 0.34, None),  # 15
        (12.003, 1.9, (1.497, 81.6)),
        (-15.625, 0.5, (1.8061, 33.3)),
        (7.236, 0.85, None),
        (28.215, 1.63, (1.497, 81.6)),
        (-18.581, d20, None),  # 20
        (11.954, 2.19, (1.48749, 70.4)),
        (-48.92, 0.6, (1.76182, 26.6)),
        (98.581, d23, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.3, None),  # 25
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d27, None),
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

"""US12800890B2/example-4: zoom lens, 12 elements, 12.4 to 29.1 mm, f/4.1 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d17, d21
    1: (12.4, 4.1, 18.82, 1.88, 3.22),
    2: (18.7, 5.13, 10.1, 2.57, 11.26),
    3: (29.1, 6.4, 1.38, 6.15, 16.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, 3.85197e-04, 2.12676e-06, -1.6019e-08),
    21: (0.0, 3.61567e-04, 1.65279e-06, -1.63872e-08),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.261, 1.0, (1.83481, 42.7)),  # 1
        (13.074, 5.81, None),
        (276.885, 1.0, (1.59282, 68.6)),
        (15.738, 2.68, None),
        (19.172, 2.44, (1.85478, 24.8)),  # 5
        (36.771, 2.82, None),
        (-48.2, 1.0, (1.497, 81.5)),
        (-108.437, d8, None),
        (-1511.954, 2.69, (1.48749, 70.2)),
        (-29.176, 2.5, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (20.25, 3.66, (1.83481, 42.7)),
        (-13.782, 1.49, (1.90366, 31.3)),
        (0.0, 5.09, None),
        (26.812, 0.9, (1.804, 46.5)),  # 15
        (8.906, 4.06, (1.497, 81.5)),
        (-23.801, d17, None),
        (-23.372, 0.8, (1.60342, 38)),
        (136.314, 2.08, None),
        (-13.181, 2.0, (1.5311, 55.9)),  # 20
        (-18.384, d21, None),
        (-120.0, 4.52, (1.83481, 42.7)),
        (-27.562, 11.71, None),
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

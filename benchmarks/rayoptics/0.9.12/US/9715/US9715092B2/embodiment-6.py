"""US9715092B2/embodiment-6: zoom lens, 10 elements, 1.94 to 9.71 mm, f/1.6 to 3.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d16, d18
    1: (1.94, 1.6, 27.47, 1.5, 3.16),
    2: (2.74, 1.76, 17.71, 3.27, 3.67),
    3: (9.71, 3.5, 1.5, 12.22, 14.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.198402, -5.14881e-05, 8.07605e-09, 1.00915e-09, -6.08754e-12),
    11: (0.0, 9.74683e-05, -2.01144e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.302, 1.3, (1.788, 47.4)),  # 1
        (12.687, 5.24, None),
        (35.463, 0.9, (1.788, 47.4)),
        (7.891, 9.33, None),
        (-18.952, 0.55, (1.755, 52.3)),  # 5
        (23.066, 0.15, None),
        (19.962, 1.75, (1.95906, 17.5)),
        (455.674, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (14.477, 5.55, (1.6935, 53.2)),  # 10
        (-45.648, 3.22, None),
        (46.602, 0.45, (1.84666, 23.8)),
        (10.603, 3.14, (1.497, 81.5)),
        (-18.163, 0.15, None),
        (247.748, 1.21, (1.497, 81.5)),  # 15
        (-28.226, d16, None),
        (-51.679, 0.8, (1.7725, 49.6)),
        (95.706, d18, None),
        (15.297, 2.66, (1.497, 81.5)),
        (-38.203, 2.0, None),  # 20
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
print(json.dumps(out))

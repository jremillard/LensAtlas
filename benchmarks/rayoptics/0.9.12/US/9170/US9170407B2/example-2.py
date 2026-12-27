"""US9170407B2/example-2: zoom lens, 9 elements, 4.41 to 52.65 mm, f/3.67 to 7.19. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d16, d18
    1: (4.41, 3.67, 0.33, 15.4, 3.55, 2.6),
    2: (26.2, 5.5, 13.24, 2.61, 5.32, 7.77),
    3: (52.65, 7.19, 16.41, 0.55, 15.7, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (211.834, 9.82232e-06, -1.68796e-08, 7.28713e-11),
    4: (-522.778, 2.8815e-04, -5.20263e-06, 2.784e-08),
    5: (0.241106, 5.12556e-04, 1.23025e-05, 2.98141e-07),
    11: (-0.0883597, -8.56019e-04, -1.44733e-05, 0.0),
    12: (-6.36725, 5.12214e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.024, 0.65, (1.84666, 23.8)),  # 1
        (13.567, 3.57, (1.61881, 63.9)),
        (-324.889, d3, None),
        (-72.744, 0.5, (1.88202, 37.2)),
        (6.109, 2.56, None),  # 5
        (-45.1, 0.3, (1.7725, 49.6)),
        (14.416, 0.05, None),
        (8.789, 1.34, (1.95906, 17.5)),
        (23.782, d9, None),
        (0.0, -0.2, None),  # 10: stop
        (5.08, 1.39, (1.62263, 58.2)),
        (-14.894, 0.1, None),
        (3.791, 1.17, (1.51633, 64.1)),
        (12.488, 0.3, (2.001, 29.1)),
        (3.118, 1.34, None),  # 15
        (0.0, d16, None),
        (10.576, 1.64, (1.60311, 60.6)),
        (58.426, d18, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.04, None),  # 20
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))

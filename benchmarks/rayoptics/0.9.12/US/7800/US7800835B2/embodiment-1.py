"""US7800835B2/embodiment-1: zoom lens, 8 elements, 18.5 to 53.5 mm, f/3.59 to 5.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d17
    1: (18.5, 3.59, 42.32, 38.502986),
    2: (31.52, 4.59, 17.6311, 52.765007),
    3: (53.5, 5.75, 3.218733, 76.841795),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.4217e-05, -3.1163e-07, 1.2238e-09, -2.1322e-12),
    4: (-0.8204, 5.141e-05, -4.4479e-07, 1.9674e-09, -4.0118e-12),
    15: (0.0, 6.0513e-05, 1.7083e-07, -5.7691e-10, 1.0419e-11),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.2208, 1.7, (1.7725, 49.6)),  # 1: stop
        (18.3028, 0.5748, None),
        (18.5265, 2.2, (1.529962, 55.8)),
        (12.1167, 9.8036, None),
        (24.2439, 3.3268, (1.846663, 23.7)),  # 5
        (35.4625, d6, None),
        (0.0, 1.5, None),
        (18.5569, 4.384, (1.51823, 58.9)),
        (-508.1872, 3.0, None),
        (0.0, 1.0, None),  # 10
        (26.227, 4.5698, (1.496997, 81.6)),
        (-22.9507, 1.0, (1.834001, 37.3)),
        (37.4662, 1.7579, None),
        (-133.1549, 1.4617, (1.529962, 55.8)),
        (-67.0595, 2.6193, None),  # 15
        (-28.1119, 2.0388, (1.487489, 70.4)),
        (-15.9169, d17, None),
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

"""US7800835B2/embodiment-2: zoom lens, 9 elements, 18.5 to 53.5 mm, f/3.59 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d17
    1: (18.5, 3.59, 43.1912, 38.734855),
    2: (31.52, 4.56, 18.6359, 52.939131),
    3: (53.5, 5.77, 4.2964, 76.931439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.7778e-05, -3.7902e-07, 1.5664e-09, -2.7367e-12),
    4: (-0.6179, 3.3097e-05, -5.7868e-07, 2.5885e-09, -5.1844e-12),
    14: (0.0, 7.0259e-05, 2.6014e-07, -1.8124e-10, 1.4396e-11),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.9357, 1.7, (1.7725, 49.6)),  # 1
        (18.0216, 0.7235, None),
        (17.7152, 2.2, (1.529962, 55.8)),
        (11.9093, 9.9873, None),
        (23.4743, 3.3666, (1.846663, 23.7)),  # 5
        (32.5433, d6, None),
        (18.1222, 4.5367, (1.51742, 52.1)),
        (-367.1211, 2.0, None),
        (0.0, 1.0, None),  # 9: stop
        (21.612, 3.7954, (1.496997, 81.6)),  # 10
        (-32.4448, 1.0, (1.834001, 37.3)),
        (25.9333, 1.9302, None),
        (-237.9522, 1.4617, (1.529962, 55.8)),
        (-46.2113, 2.6984, None),
        (-21.7033, 1.0, (1.806099, 33.2)),  # 15
        (-28.7809, 2.2292, (1.487489, 70.4)),
        (-14.5574, d17, None),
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

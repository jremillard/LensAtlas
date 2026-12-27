"""US9201225B2/embodiment-1: zoom lens, 7 elements, 5.05 to 18.25 mm, f/1.91 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d5, d13, d15
    1: (5.05, 1.91, 3.5, 11.5, 3.34, 2.9),
    2: (10.29, 4.09, 5.28, 0.5, 10.13, 2.8),
    3: (18.25, 5.85, 1.42, 0.5, 20.32, 2.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -2.24468e-04, 6.41337e-06, -5.15297e-08, -2.13056e-10),
    2: (-2.26664, 9.33605e-04, -2.01163e-05, 9.37294e-07, -1.63131e-08),
    6: (-0.120723, -1.0787e-04, 1.70602e-06, 7.62863e-08, 1.7134e-08),
    7: (2327.95, 1.21576e-04, 2.00095e-06, 6.73308e-07, -1.26149e-08),
}  # fmt: skip


def rows(d4, d5, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-89882.247, 1.1, (1.84954, 40.1)),  # 1: stop
        (5.48, 2.21, None),
        (10.461, 1.6, (1.94595, 18)),
        (21.049, d4, None),
        (0.0, d5, None),  # 5
        (6.649, 2.3, (1.7433, 49.3)),
        (195.77, 0.17, None),
        (5.668, 1.65, (1.51633, 64.1)),
        (40.094, 0.5, (1.80518, 25.4)),
        (3.904, 2.64, None),  # 10
        (12.109, 1.4, (1.72, 50.2)),
        (397.545, 0.29, None),
        (0.0, d13, None),
        (13.22, 1.7, (1.48749, 70.2)),
        (-333.999, d15, None),  # 15
        (0.0, 0.84, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
print(json.dumps(out))

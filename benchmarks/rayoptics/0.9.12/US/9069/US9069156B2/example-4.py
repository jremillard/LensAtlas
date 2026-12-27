"""US9069156B2/example-4: zoom lens, 13 elements, 4.42 to 208 mm, f/3.5 to 7.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d12, d19, d21, d24
    1: (4.42, 3.5, 0.78, 35.95, 9.99, 2.98, 4.69, 10.8),
    2: (12.67, 5.0, 14.02, 17.16, 1.81, 4.99, 5.91, 18.21),
    3: (208.0, 7.07, 60.14, 1.31, 0.09, 8.58, 26.52, 10.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.0053, 1.06429e-05, 3.26152e-07, 9.58317e-09, 2.62605e-10),
    14: (-546043.0, -1.36233e-05, 1.09625e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (91.809, 1.8, (1.91082, 35.3)),  # 1
        (49.682, 5.14, (1.497, 81.5)),
        (-172.691, 0.18, None),
        (40.799, 3.19, (1.497, 81.5)),
        (125.399, d5, None),  # 5
        (264.824, 0.95, (1.883, 40.8)),
        (8.654, 4.75, None),
        (-34.29, 0.7, (1.7725, 49.6)),
        (29.514, 0.2, None),
        (17.261, 2.03, (1.95906, 17.5)),  # 10
        (68.338, d11, None),
        (0.0, d12, None),  # 12: stop
        (10.682, 2.55, (1.55332, 71.7)),
        (-1301.722, 1.88, None),
        (25.419, 0.6, (1.7725, 49.6)),  # 15
        (11.168, 0.32, None),
        (15.838, 0.6, (2.0033, 28.3)),
        (11.699, 2.19, (1.497, 81.5)),
        (-26.225, d19, None),
        (27.27, 0.7, (1.91082, 35.3)),  # 20
        (16.857, d21, None),
        (22.14, 2.7, (1.7725, 49.6)),
        (-20.954, 0.6, (1.91082, 35.3)),
        (-323.774, d24, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 25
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
print(json.dumps(out))

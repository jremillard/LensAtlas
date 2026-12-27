"""US9069156B2/example-1: zoom lens, 13 elements, 5 to 208 mm, f/3.5 to 7.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d12, d19, d21, d24
    1: (5.0, 3.5, 0.78, 33.93, 11.32, 3.6, 5.56, 10.89),
    2: (12.64, 5.0, 13.96, 16.43, 4.43, 4.14, 5.69, 18.82),
    3: (208.0, 7.07, 59.59, 1.4, 0.0, 8.33, 27.38, 10.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.861394, 6.4351e-06, 4.28494e-07, -7.79572e-09, 2.62605e-10),
    14: (-3115240.0, 4.30164e-06, 5.58889e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (91.764, 1.8, (1.91082, 35.3)),  # 1
        (49.636, 4.38, (1.497, 81.5)),
        (-171.988, 0.18, None),
        (40.807, 3.01, (1.497, 81.5)),
        (126.402, d5, None),  # 5
        (157.21, 0.95, (1.883, 40.8)),
        (8.768, 4.76, None),
        (-35.634, 0.7, (1.7725, 49.6)),
        (30.47, 0.2, None),
        (17.427, 1.78, (1.95906, 17.5)),  # 10
        (65.831, d11, None),
        (0.0, d12, None),  # 12: stop
        (10.728, 2.99, (1.55332, 71.7)),
        (-2789.552, 1.65, None),
        (24.031, 0.6, (1.7725, 49.62)),  # 15
        (11.205, 0.36, None),
        (15.956, 0.6, (2.001, 29.1)),
        (11.273, 2.37, (1.497, 81.5)),
        (-28.103, d19, None),
        (31.461, 0.7, (1.70154, 41.2)),  # 20
        (16.418, d21, None),
        (23.373, 2.76, (1.801, 35)),
        (-20.628, 0.6, (1.84666, 23.8)),
        (402.226, d24, None),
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

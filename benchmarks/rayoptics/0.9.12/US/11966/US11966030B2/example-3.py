"""US11966030B2/example-3: zoom lens, 10 elements, 31.062 to 58.506 mm, f/5.76 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d7, d14, d18
    1: (31.062, 5.76, 20.257, 1.0, 2.34),
    2: (44.73, 5.77, 9.31, 1.228, 13.059),
    3: (58.506, 5.77, 1.255, 2.653, 19.689),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    11: (0.0, -2.3183977e-04, 1.9868927e-06, 3.4257964e-07, 3.6614054e-07, -3.5045121e-08, -9.0930354e-10, 1.4875183e-10),
    12: (0.0, -1.4214998e-04, -2.9656599e-06, 2.6194127e-06, 2.4386812e-08, -1.6384001e-08, 2.2953942e-10, 2.6214402e-11),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.89184, 1.694, (1.92286, 20.88)),  # 1
        (19.97616, 7.793, None),
        (-189.48592, 1.26, (1.497, 81.61)),
        (25.64305, 4.941, (1.963, 24.11)),
        (190.72948, 4.157, None),  # 5
        (-55.4694, 1.0, (1.48749, 70.44)),
        (-175.58702, d7, None),
        (16.13878, 3.972, (1.497, 81.61)),
        (-65.6556, 0.667, None),
        (0.0, 5.81, None),  # 10: stop
        (-62.5401, 1.169, (1.68948, 31.02)),
        (145.82688, 3.951, None),
        (-260.43747, 2.949, (1.497, 81.61)),
        (-16.4796, d14, None),
        (30.04223, 1.5, (1.963, 24.11)),  # 15
        (20.80076, 7.772, None),
        (-15.6642, 1.0, (1.6398, 34.47)),
        (-32.85641, d18, None),
        (-187.09863, 3.671, (1.92286, 20.88)),
        (-81.25018, 18.784, None),  # 20
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, 1.132, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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

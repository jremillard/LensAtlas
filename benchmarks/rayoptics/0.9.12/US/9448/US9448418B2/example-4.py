"""US9448418B2/example-4: zoom lens, 12 elements, 16.5 to 48.59 mm, f/3.6 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d21, d25
    1: (16.5, 3.6, 0.7, 14.35, 2.2, 2.37459),
    2: (27.99, 4.57, 7.97, 7.39, 13.28, 2.378259),
    3: (48.59, 5.76, 21.38, 3.12, 25.02, 2.365535),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 2.967213e-04, -5.4955966e-04, 1.3511333e-04, -1.42227e-05, 9.2033531e-08, 5.9200809e-08, 3.0971072e-09, -1.3923193e-10, -3.3623728e-11, -3.2954555e-12, -1.1080966e-13, 6.0145658e-15, 1.7701054e-15, 2.4843809e-16, 4.2166955e-19, 4.2308906e-18, 2.3888337e-19, -7.5272974e-20),
    7: (0.0, -2.1892949e-04, -2.4673796e-04, 4.7754473e-05, -1.0776574e-06, -6.8294433e-07, 8.7686793e-09, 8.4031379e-09, 6.6038494e-10, -2.5255928e-11, -1.1712202e-11, -1.3946328e-12, -3.9487643e-14, 9.6566158e-15, 2.1111601e-15, 1.7484288e-16, -3.8321743e-18, -2.2140997e-18, -3.7026635e-20),
    11: (0.0, -8.2983816e-06, -1.0903663e-04, 3.9947552e-05, -8.981958e-06, -1.9084984e-06, 9.1885918e-07, -1.0129499e-07, 3.1103377e-09, -8.8263964e-10, 1.7287195e-11, 2.8125655e-11, 2.3977508e-12, -6.1312525e-13, -1.0719878e-13, -1.2066232e-14, 2.6442409e-15, 1.1281265e-15, -1.2731435e-16),
    12: (0.0, -9.7334742e-07, 3.8530133e-05, -5.7115607e-05, 2.7528873e-05, -5.8665589e-06, 2.6958767e-07, -6.6758591e-09, 1.982707e-08, -3.3128209e-10, -5.0460072e-10, -7.4128698e-11, 6.9448678e-12, 6.0097044e-12, -8.075815e-13, -1.6327537e-14, -3.9861242e-16, 1.4322616e-15, -8.6222508e-17),
    16: (0.0, -2.2884532e-04, 1.901354e-04, -3.5479825e-05, 2.0361279e-06, 6.3751523e-07, 4.9107752e-08, -7.6046835e-09, -2.9051179e-09, -4.2111471e-10, -1.3360337e-11, 9.9190349e-12, 3.1655886e-12, 5.2049778e-13, 3.4342588e-14, -9.5279779e-15, -4.2244087e-15, -6.6044624e-16, 1.3773764e-16),
    17: (0.0, -4.6886096e-05, 1.1644194e-04, -1.5775715e-05, 9.6107425e-07, 4.5308513e-08, 2.4602042e-08, 5.9680459e-09, 7.4130689e-10, -2.1682215e-11, -3.5845458e-11, -1.0038829e-11, -1.7245978e-12, -1.3337483e-13, 2.8221441e-14, 1.5516333e-14, 3.6045923e-15, 2.8661253e-16, -1.6924525e-16),
}  # fmt: skip


def rows(d3, d9, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.0204, 1.36, (1.92286, 18.9)),  # 1
        (35.444, 5.2, (1.83481, 42.73)),
        (169.7109, d3, None),
        (46.1295, 1.0, (1.883, 40.76)),
        (10.3417, 6.2, None),  # 5
        (-77.7133, 1.05, (1.58063, 59.15)),
        (24.4564, 0.1, None),
        (18.7277, 2.5, (1.94595, 17.98)),
        (42.0003, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (21.9513, 3.3, (1.80348, 40.44)),
        (-90.2615, 1.82, None),
        (0.0, 0.71, (1.8, 29.84)),
        (13.6541, 4.71, (1.497, 81.54)),
        (-13.6541, 2.2, None),  # 15
        (-77.0729, 1.0, (1.58063, 59.15)),
        (48.5929, 5.2, None),
        (53.1272, 3.1, (1.618, 63.33)),
        (-29.6603, 3.6, None),
        (-17.9241, 0.8, (1.53172, 48.84)),  # 20
        (0.0, d21, None),
        (0.0, 2.8, (1.71299, 53.87)),
        (-75.5885, 11.95, None),
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

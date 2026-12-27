"""US9261686B2/example-3: zoom lens, 9 elements, 28.81 to 67.89 mm, f/3.61 to 5.61. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d14, d16
    1: (28.81, 3.61, 30.409, 3.002, 7.194),
    2: (43.29, 4.33, 13.122, 7.34, 10.83),
    3: (67.89, 5.61, 1.2, 13.318, 19.206),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -3.29958e-06, -4.71983e-08, 3.20268e-10),
    8: (0.0, 6.88211e-06, -3.44571e-08, 2.73628e-10),
    13: (0.0, 1.09085e-06, -3.76634e-08, 2.22902e-09),
    14: (0.0, 8.39798e-06, -3.39205e-08, 2.61502e-09),
    15: (0.0, -8.84129e-07, -1.40356e-07, 6.574e-10),
    16: (0.0, 1.47472e-05, -2.44386e-07, 8.7116e-10),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.815, 1.5, (1.8348, 42.72)),  # 1
        (19.6849, 8.014, None),
        (-182.7875, 1.0, (1.8348, 42.72)),
        (52.1342, 2.453, None),
        (35.4326, 2.471, (1.9229, 20.88)),  # 5
        (70.5496, d6, None),
        (23.3136, 3.212, (1.6188, 63.85)),
        (-138.5374, 4.705, None),
        (0.0, 1.2, None),  # 9: stop
        (17.762, 2.863, (1.497, 81.61)),  # 10
        (398.8618, 0.9, (1.6477, 33.84)),
        (14.7952, 2.5, None),
        (31.0267, 2.356, (1.5831, 59.46)),
        (-67.3355, d14, None),
        (785.3945, 0.8, (1.8061, 40.73)),  # 15
        (26.5095, d16, None),
        (-50.0, 2.498, (1.7552, 27.53)),
        (-29.93, 28.736, None),
        (0.0, 2.5, (1.5168, 64.2)),
        (0.0, 1.0, None),  # 20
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

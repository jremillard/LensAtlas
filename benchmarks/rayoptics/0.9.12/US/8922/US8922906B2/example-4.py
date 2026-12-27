"""US8922906B2/example-4: zoom lens, 25 elements, 26.365 to 68.812 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d16, d23, d25
    1: (26.365, 2.65, 0.999, 36.778, 15.861),
    2: (46.929, 2.65, 32.455, 8.805, 12.378),
    3: (68.812, 2.65, 48.482, 3.731, 1.424),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    17: (0.0, 1.0471412e-06, 4.5871022e-09, -5.7073608e-11, 4.9525653e-13, -2.5957697e-15, 8.3137673e-18, -1.5803584e-20, 1.630324e-23, -6.9702889e-27),
}  # fmt: skip


def rows(d16, d23, d25):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (126.798, 3.832, (1.816, 46.62)),  # 1
        (40.51, 17.379, None),
        (-79.608, 3.501, (1.816, 46.62)),
        (254.994, 0.299, None),
        (96.546, 9.639, (1.80519, 25.46)),  # 5
        (-285.029, 2.034, None),
        (251.752, 4.521, (1.6398, 34.46)),
        (77.796, 14.999, (1.618, 63.33)),
        (-165.52, 15.155, None),
        (-141.344, 3.021, (1.8061, 33.27)),  # 10
        (70.82, 11.143, (1.497, 81.54)),
        (-120.163, 0.119, None),
        (142.972, 10.0, (1.618, 63.33)),
        (-99.294, 0.119, None),
        (81.176, 3.911, (1.72047, 34.71)),  # 15
        (181.178, d16, None),
        (51.628, 2.999, (1.84666, 23.78)),
        (26.227, 8.452, None),
        (-92.627, 1.509, (1.43875, 94.93)),
        (31.561, 6.67, (1.80519, 25.46)),  # 20
        (-476.757, 3.758, None),
        (-45.171, 0.999, (1.8, 29.84)),
        (-105.698, d23, None),
        (-50.553, 0.999, (1.43875, 94.93)),
        (-485.171, d25, None),  # 25
        (0.0, 2.299, None),  # 26: stop
        (583.611, 2.375, (1.8061, 40.92)),
        (-133.574, 0.12, None),
        (40.299, 4.479, (1.84139, 24.56)),
        (544.727, 1.464, None),  # 30
        (32.391, 7.095, (1.43875, 94.93)),
        (-60.132, 0.999, (1.883, 40.76)),
        (33.438, 2.174, None),
        (29.719, 8.319, (1.497, 81.54)),
        (-50.843, 0.121, None),  # 35
        (50.566, 1.011, (1.84666, 23.78)),
        (16.349, 6.614, (1.51633, 64.14)),
        (-223.801, 1.636, None),
        (-39.031, 1.209, (1.62588, 35.7)),
        (20.448, 9.418, (1.51633, 64.14)),  # 40
        (-20.448, 0.282, None),
        (-19.348, 0.999, (1.54814, 45.79)),
        (34.719, 7.057, None),
        (61.564, 4.932, (1.84139, 24.56)),
        (-76.602, 5.89, None),  # 45
        (0.0, 2.0, (1.51632, 64)),
        (0.0, 10.0, None),
        (0.0, 2.49, (1.51632, 64)),
        (0.0, 19.334, None),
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

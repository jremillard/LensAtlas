"""US12055699B2/example-2: zoom lens, 17 elements, 72.075 to 291.184 mm, f/4.12 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d18, d23, d28
    1: (72.075, 4.12, 1.285, 14.647, 6.015, 12.943, 2.52),
    2: (144.15, 5.2, 43.002, 6.105, 8.482, 12.086, 13.722),
    3: (291.184, 5.77, 81.265, 1.786, 16.446, 2.27, 22.611),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    14: (0.0, -1.9928253e-06, -8.7170296e-07, 2.303545e-07, -3.4175125e-08, 2.1044007e-09, 4.0533371e-12, -5.2428824e-12),
    15: (0.0, 8.5881366e-06, -1.104125e-06, 2.8920056e-07, -4.3448393e-08, 3.2281461e-09, -8.4229097e-11, -2.4193979e-12),
}  # fmt: skip


def rows(d5, d12, d18, d23, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (250.87223, 2.0, (1.8061, 33.27)),  # 1
        (105.30174, 5.927, (1.48749, 70.42)),
        (-303.5276, 0.1, None),
        (87.46594, 4.389, (1.497, 81.59)),
        (399.65657, d5, None),  # 5
        (140.62589, 2.785, (1.48749, 70.42)),
        (-140.62589, 8.374, None),
        (0.0, 1.01, (1.83481, 42.74)),
        (18.3354, 3.05, (1.89286, 20.36)),
        (36.43153, 2.712, None),  # 10
        (-31.28675, 1.0, (1.91082, 35.25)),
        (-79.39477, d12, None),
        (0.0, 0.75, None),  # 13: stop
        (19.98987, 4.043, (1.58313, 59.38)),
        (97.37526, 6.858, None),  # 15
        (35.73001, 1.0, (1.883, 39.22)),
        (13.9411, 5.223, (1.497, 81.59)),
        (-241.76478, d18, None),
        (132.4569, 2.361, (1.788, 47.37)),
        (-50.27079, 0.86, None),  # 20
        (-23.33672, 1.01, (1.6398, 34.47)),
        (23.33672, 3.75, (1.8707, 40.73)),
        (-43.37114, d23, None),
        (76.20188, 1.0, (1.741, 52.64)),
        (17.84587, 1.707, None),  # 25
        (-965.00477, 3.782, (1.64769, 33.79)),
        (-13.93074, 1.0, (1.788, 47.37)),
        (0.0, d28, None),
        (-47.33994, 2.692, (1.91082, 35.25)),
        (-29.43105, 26.295, None),  # 30
        (0.0, 2.85, (1.54763, 54.98)),
        (0.0, 1.118, None),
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
print(json.dumps(out))

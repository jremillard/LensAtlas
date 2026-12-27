"""US11125983B2/example-4: zoom lens, 24 elements, 8.096 to 187.095 mm, f/1.89 to 2.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d12, d21, d24, d32
    1: (8.096, 1.89, 1.036, 50.98, 10.0, 30.175),
    2: (59.747, 1.89, 44.166, 3.311, 14.189, 30.525),
    3: (187.095, 2.96, 52.505, 2.837, 1.294, 35.556),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (0.0, 1.005294e-07, 5.2398512e-11, -1.7512379e-13, 3.7976355e-16, -4.8613057e-19, 3.8205957e-22, -1.8037912e-25, 4.6844462e-29, -5.136947e-33),
    13: (0.0, 4.8215119e-06, -2.2632499e-08, 5.9063251e-10, -1.7505673e-11, 3.4477805e-13, -3.8829536e-15, 2.428405e-17, -7.8718639e-20, 1.0306027e-22),
}  # fmt: skip


def rows(d12, d21, d24, d32):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-156.56421, 2.0, (1.8061, 33.27)),  # 1
        (221.88779, 1.481, None),
        (237.53179, 11.07, (1.43387, 95.18)),
        (-168.43113, 0.12, None),
        (373.95224, 6.92, (1.437, 95.1)),  # 5
        (-275.4858, 7.246, None),
        (148.64138, 8.14, (1.43387, 95.18)),
        (-485.06373, 0.12, None),
        (123.38062, 9.87, (1.437, 95.1)),
        (-263.36724, 0.6, None),  # 10
        (58.45696, 4.79, (1.76385, 48.49)),
        (93.65707, d12, None),
        (79.89145, 0.9, (2.00101, 28.79)),
        (14.38782, 5.733, None),
        (-47.26968, 0.71, (1.84975, 43.74)),  # 15
        (105.297, 6.29, (1.90303, 19.85)),
        (-14.214, 0.74, (2, 29.28)),
        (317.86072, 0.487, None),
        (38.02948, 3.15, (1.85694, 29.62)),
        (-160.723, 0.73, (1.96609, 32.86)),  # 20
        (196.72371, d21, None),
        (-29.99418, 0.75, (1.95367, 32.63)),
        (57.34091, 3.0, (2, 17.01)),
        (-152.69745, d24, None),
        (0.0, 1.98, None),  # 25: stop
        (-381.92561, 3.442, (1.63399, 43.34)),
        (-40.04702, 0.12, None),
        (138.76848, 2.353, (1.729, 49.12)),
        (-227.63003, 4.094, None),
        (54.49869, 5.642, (1.49999, 55.01)),  # 30
        (-45.78958, 0.92, (2.00001, 28)),
        (-790.07272, d32, None),
        (1012.64299, 5.439, (1.8195, 24.02)),
        (-58.29896, 3.69, None),
        (40.95089, 5.532, (1.48872, 65.25)),  # 35
        (-48.74311, 0.86, (1.99999, 28)),
        (38.67218, 1.968, None),
        (68.95376, 7.451, (1.54481, 53.6)),
        (-32.29984, 0.88, (1.99999, 28)),
        (-72.43781, 0.126, None),  # 40
        (59.81779, 8.372, (1.59148, 40.9)),
        (-50.83761, 0.2, None),
        (0.0, 1.0, (1.5278, 58.67)),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),  # 45
        (0.0, 10.341, None),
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

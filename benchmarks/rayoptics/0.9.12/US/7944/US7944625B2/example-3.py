"""US7944625B2/example-3: camera lens, 13 elements, 24.54 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 24.54 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (0.0, -5.6034e-06, -8.8149e-09, 3.9223e-12, -2.2756e-14),
    23: (0.0, -1.1961e-05, -2.8659e-09, -7.0647e-12, -1.3455e-14),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.588, 2.9, (1.83481, 42.7)),  # 1
    (27.134, 8.59, None),
    (78.633, 3.35, (1.58373, 59)),
    (26.588, 6.91, None),
    (104.899, 5.15, (1.883, 40.8)),  # 5
    (-104.899, 0.89, None),
    (-72.964, 2.1, (1.497, 81.5)),
    (46.394, 5.95, (1.83481, 42.7)),
    (-224.128, 3.78, None),
    (37.165, 6.85, (1.834, 37.2)),  # 10
    (-46.716, 1.5, (1.60342, 38)),
    (19.654, 5.07, None),
    (-76.688, 1.3, (1.65412, 39.7)),
    (76.688, 0.2, None),
    (26.781, 6.55, (1.497, 81.5)),  # 15
    (-64.437, 3.4, None),
    (0.0, 6.64, None),  # 17: stop
    (-18.579, 3.55, (1.48749, 70.2)),
    (-15.481, 1.6, (1.84666, 23.8)),
    (-42.869, 0.2, None),  # 20
    (103.587, 8.2, (1.618, 63.4)),
    (-28.2, 0.2, None),
    (-116.641, 6.0, (1.851, 40.4)),
    (-33.79, 38.48, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))

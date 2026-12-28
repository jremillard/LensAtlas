"""US8320053B2/embodiment-1: zoom lens, 12 elements, 127.61 mm, f/3.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 127.61 / 3.95

ASPHERES = {  # surface: conic constant, A4, A6
    16: (0.0, 7.47648e-05, -1.64583e-06),
    17: (0.0, 0.000270888, -1.85763e-06),
    22: (-0.49373, -0.000176554, -2.1963e-06),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (66.86817, 1.2, (1.84666, 23.8)),  # 1
    (38.16098, 6.602, (1.497, 81.6)),
    (-1373.59827, 0.15, None),
    (38.33234, 3.495, (1.62041, 60.3)),
    (108.37417, 0.15, None),  # 5
    (26.32758, 4.009, (1.497, 81.6)),
    (73.36717, 25.1, None),
    (42.57972, 0.8, (1.883, 40.8)),
    (8.14724, 2.61, None),
    (-26.06181, 0.501, (1.8042, 46.5)),  # 10
    (7.77862, 1.535, None),
    (10.12112, 2.87, (1.84666, 23.8)),
    (-35.09253, 0.501, (1.883, 40.8)),
    (22.58731, 1.7, None),
    (0.0, 1.0, None),  # 15: stop
    (8.64379, 2.591, (1.58913, 61.3)),
    (100, 0.15, None),
    (11.20512, 0.8, (1.6727, 32.2)),
    (6.92804, 14.78, None),
    (29.3099, 0.8, (1.84666, 23.8)),  # 20
    (10.20742, 0.15, None),
    (7.6082, 3.567, (1.58913, 61.3)),
    (-13.01704, 1.11, None),
    (0.0, 2.01, (1.5168, 64.2)),
    (0.0, 3.54, None),  # 25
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

"""US7633690B2/embodiment-1: miniature camera lens, 4 elements, 3.64 mm, f/2.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.64 / 2.94

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (-0.814857, 0.0933546, 0.156291, -0.270276, 0.491412),
    2: (-1.020496, 0.0360552, 0.0, 0.0, 0.0),
    3: (5.618813, 0.0374498, -0.245422, 0.880929, -0.346733),
    4: (0.0, 0.0482883, -0.0366867, -0.00103528, 0.374112),
    5: (0.0, -0.0799988, 0.162944, -0.231694, 0.105829),
    6: (-4.000614, -0.254496, 0.451907, -0.232175, 0.0344666),
    7: (-1.766567, 0.244689, -0.0879476, 0.0172483, -0.00180884),
    8: (0.0, 0.135029, -0.0618082, 0.0135973, -0.00103097),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.1736, 0.45, (1.68976, 52.7)),  # 1: stop
    (2.7574, 0.372, None),
    (-1.8155, 0.4, (1.632, 23.4)),
    (-4.2562, 0.359, None),
    (-4.7608, 0.573, (1.53318, 57)),  # 5
    (-0.9945, 0.426, None),
    (-0.7556, 0.61, (1.53318, 57)),
    (-2.1256, 0.4, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.31, None),  # 10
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

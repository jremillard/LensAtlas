"""US7164544B2/example-1: telephoto lens, 15 elements, 294 mm, f/4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 294 / 4.14

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (-14.40392, 4.99532e-09, -1.82198e-11, 3.1595e-15, -2.18706e-19),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 3.3, (1.586, 58.6)),  # 1
    (0.0, 0.15, None),
    (150.401, 8.04, (1.60311, 60.6)),
    (-313.692, 0.15, None),
    (66.327, 8.15, (1.60311, 60.6)),  # 5
    (201.453, 4.22, (1.63555, 22.7)),
    (-356.398, 0.33, None),
    (-330.18, 3.4, (1.84666, 23.8)),
    (95.662, 0.15, None),
    (48.361, 7.95, (1.48749, 70.2)),  # 10
    (122.204, 4.88, None),
    (48.049, 3.0, (1.7725, 49.6)),
    (33.156, 11.77, None),
    (0.0, 4.0, None),  # 14: stop
    (217.377, 2.69, (1.84666, 23.8)),  # 15
    (-291.113, 2.0, (1.883, 40.8)),
    (81.708, 31.54, None),
    (51.063, 1.6, (1.84666, 23.8)),
    (21.417, 6.71, (1.59551, 39.2)),
    (-114.152, 0.15, None),  # 20
    (97.843, 3.58, (1.84666, 23.8)),
    (-57.175, 1.5, (1.7725, 49.6)),
    (25.819, 8.42, None),
    (-34.289, 1.5, (1.7725, 49.6)),
    (-117.034, 0.44, None),  # 25
    (56.461, 11.42, (1.51633, 64.1)),
    (-17.994, 1.8, (1.48749, 70.2)),
    (-70.708, 70.1264, None),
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
print(json.dumps(out))

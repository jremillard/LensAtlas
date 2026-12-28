"""US8081392B2/example-3: zoom lens, 18 elements, 22.08 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 22.08 / 2.04

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    9: (0.0, 2.33955e-05, -1.46412e-07, 5.37937e-10, -1.32462e-12),
    10: (0.0, 7.38718e-06, -1.66142e-07, 3.75503e-10, -1.27423e-12),
    33: (0.0, -1.05652e-05, 6.57981e-10, 4.92273e-11, -8.47219e-14),
    34: (0.0, 4.57324e-06, -1.30667e-08, 5.78315e-11, -9.06114e-14),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (388.432, 2.63, (1.84666, 23.78)),  # 1
    (116.328, 0.19, None),
    (120.478, 6.23, (1.7725, 49.6)),
    (0.0, 0.2, None),
    (55.418, 6.31, (1.7725, 49.6)),  # 5
    (106.616, 9.28, None),
    (58.092, 2.01, (1.883, 40.76)),
    (15.659, 8.62, None),
    (499.999, 1.92, (1.58253, 59.32)),
    (31.329, 6.88, None),  # 10
    (-22.54, 1.62, (1.48749, 70.23)),
    (-34.382, 0.15, None),
    (109.408, 4.13, (1.84666, 23.78)),
    (-52.304, 6.2, None),
    (-53.386, 1.61, (1.62004, 36.26)),  # 15
    (90.446, 0.15, None),
    (74.131, 2.68, (1.7859, 44.2)),
    (577.522, 11.81, None),
    (0.0, 1.7, None),  # 19: stop
    (54.962, 2.98, (1.6398, 34.46)),  # 20
    (477.175, 0.15, None),
    (44.882, 3.94, (1.6228, 57.05)),
    (-400.001, 9.25, None),
    (-37.96, 1.79, (1.57501, 41.5)),
    (-300, 0.15, None),  # 25
    (90.287, 3.53, (1.497, 81.54)),
    (-67.879, 0.29, None),
    (-1026.371, 1.6, (1.68893, 31.08)),
    (21.042, 7.45, (1.43875, 94.93)),
    (-44.725, 0.17, None),  # 30
    (-40.315, 1.59, (1.90366, 31.31)),
    (-1452.783, 0.15, None),
    (45.448, 7.46, (1.4964, 81.24)),
    (-36.32, 0.15, None),
    (-2245.818, 2.9, (1.63494, 23.22)),  # 35
    (-56.553, 41.71, None),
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

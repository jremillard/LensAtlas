"""US4364644A/example-1: camera lens, 8 elements, 100 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.2

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -1.172337e-07, 6.303928e-11, -6.621355e-14, 2.08995e-17),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (108.673, 8.682, (1.804, 46.6)),  # 1
    (416.217, 0.291, None),
    (78.3267, 22.87, (1.744, 44.7)),
    (384.362, 3.992, (1.63636, 35.4)),
    (41.6885, 15.0, None),  # 5
    (0.0, 15.851, None),  # 6: stop
    (-37.8277, 2.326, (1.80518, 25.4)),
    (720.81, 17.328, (1.816, 46.6)),
    (-64.003, 0.291, None),
    (-316.428, 7.752, (1.883, 40.8)),  # 10
    (-85.8858, 0.194, None),
    (1219.053, 6.492, (1.7725, 49.6)),
    (-158.904, 0.388, None),
    (745.854, 3.488, (1.62299, 58.2)),
    (-1221.648, 71.2713, None),  # 15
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

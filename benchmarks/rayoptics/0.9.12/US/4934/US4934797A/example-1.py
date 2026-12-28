"""US4934797A/example-1: camera lens, 12 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 100 / 2

ASPHERES = {  # surface: conic constant, A4
    15: (0.0, -8.63e-07),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1270.22, 11.89, (1.6968, 55.5)),  # 1
    (11749.505, 0.41, None),
    (280.53, 7.15, (1.8061, 40.9)),
    (91.556, 30.52, None),
    (746.731, 13.29, (1.72916, 54.7)),  # 5
    (-746.731, 16.35, None),
    (226.247, 5.31, (1.7432, 49.3)),
    (84.478, 49.62, None),
    (125.329, 31.03, (1.80518, 25.4)),
    (-540.04, 10.21, None),  # 10
    (-3437.1, 29.13, (1.7432, 49.3)),
    (-66.836, 6.53, (1.80518, 25.4)),
    (-130.204, 12.66, None),
    (0.0, 5.72, None),  # 14: stop
    (-115.891, 0.41, (1.5201, 50.8)),  # 15
    (-115.891, 8.17, (1.78472, 25.7)),
    (219.01, 10.56, None),
    (-302.042, 6.12, (1.80518, 25.4)),
    (285.971, 25.85, (1.7725, 49.6)),
    (-107.758, 0.41, None),  # 20
    (-219.73, 17.14, (1.6968, 55.5)),
    (-101.248, 149.8647, None),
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

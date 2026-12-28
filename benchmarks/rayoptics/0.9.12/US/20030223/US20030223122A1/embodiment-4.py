"""US20030223122A1/embodiment-4: camera lens, 12 elements, 77.25 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 77.25 / 4.6

ASPHERES = {  # surface: conic constant, A4, A6, A8
    19: (0.0, 7.8128e-06, 1.3296e-09, 7.7529e-12),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.915, 5.76, (1.51633, 64.1)),  # 1
    (532.171, 0.1, None),
    (89.348, 1.6, (1.80518, 25.4)),
    (54.347, 1.23, None),
    (67.132, 6.37, (1.51633, 64.1)),  # 5
    (-2630.845, 2.85, None),
    (-442.085, 1.2, (1.734, 51.5)),
    (18.713, 4.76, (1.80518, 25.4)),
    (55.149, 2.75, None),
    (-52.066, 1.0, (1.8061, 40.9)),  # 10
    (187.704, 29.05, None),
    (0.0, 0.0, None),  # 12: stop
    (34.305, 4.75, (1.48749, 70.2)),
    (-120.745, 0.1, None),
    (28.015, 5.29, (1.51633, 64.1)),  # 15
    (-135.711, 1.1, (1.80518, 25.4)),
    (55.039, 1.23, None),
    (65.753, 2.0, (1.52538, 56.3)),
    (80.111, 21.12, None),
    (47.926, 3.2, (1.64769, 33.8)),  # 20
    (-47.926, 4.64, None),
    (-25.014, 1.1, (1.804, 46.6)),
    (252.943, 58.3057, None),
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

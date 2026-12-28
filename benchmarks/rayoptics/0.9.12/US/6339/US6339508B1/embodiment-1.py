"""US6339508B1/embodiment-1: camera lens, 5 elements, 9.88 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.88 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    5: (0.0, 6.18542e-05, 3.07784e-07, 0.0),
    10: (0.0, 0.000492151, -3.57904e-06, 4.22919e-08),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.746, 1.8, (1.48749, 70.23)),  # 1
    (9.841, 21.36, None),
    (0.0, 5.09, None),  # 3: stop
    (96.67, 4.16, (1.6935, 53.2)),
    (-14.943, 0.08, None),  # 5
    (9.051, 6.95, (1.62041, 60.29)),
    (-33.014, 0.98, (1.80518, 25.42)),
    (5.859, 4.21, None),
    (-51.618, 5.06, (1.58913, 61.28)),
    (-7.361, 1.5, None),  # 10
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 1.6, (1.54771, 62.84)),
    (0.0, 2.4267, None),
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

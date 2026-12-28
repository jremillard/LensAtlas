"""US8970966B2/example-1: camera lens, 6 elements, 45 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 45 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    11: (0.0, 1.1494e-05, -4.619e-08, 1.2748e-09, -2.1883e-11, 1.4551e-13),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.432, 3.44, (1.83481, 42.7)),  # 1
    (209.304, 1.2, (1.62004, 36.3)),
    (12.815, 0.44, None),
    (14.204, 2.39, (1.83481, 42.7)),
    (17.605, 2.83, None),  # 5
    (0.0, 3.35, None),  # 6: stop
    (-14.284, 1.0, (1.72825, 28.5)),
    (456.136, 2.28, (1.83481, 42.7)),
    (-29.737, 0.32, None),
    (-105.914, 2.75, (1.83481, 42.7)),  # 10
    (-20.244, 37.99, None),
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

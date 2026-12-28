"""US8970966B2/example-3: camera lens, 6 elements, 35 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 35 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    3: (0.0, -9.3583e-05, 2.6056e-06, -1.2162e-07, 1.9474e-09, -1.5434e-11),
    11: (0.0, 4.2878e-05, -7.3591e-07, 2.1396e-08, -2.498e-10, 1.1415e-12),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.11, 2.71, (1.816, 46.6)),  # 1
    (64.75, 1.2, (1.48749, 70.2)),
    (8.834, 1.58, None),
    (10.683, 5.01, (1.51823, 58.9)),
    (49.751, 2.23, None),  # 5
    (0.0, 4.32, None),  # 6: stop
    (-10.553, 2.22, (1.84666, 23.8)),
    (-31.837, 1.82, (1.7725, 49.6)),
    (-19.871, 0.35, None),
    (-127.701, 3.57, (1.7725, 49.6)),  # 10
    (-14.96, 38.01, None),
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

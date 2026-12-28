"""US7173768B2/table-9: camera lens, 9 elements, 24.48 mm, f/4.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 24.48 / 4.22

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (-6.138, 0.0001516, -9.451e-07, -3.343e-09, -3.631e-09),
    6: (6.124, 0.0001617, 5.028e-06, -7.939e-08, 1.602e-09),
    13: (0.621, -0.0005916, -2.124e-05, -7.263e-07, -2.93e-08),
    15: (5.634, -0.0013, -3.833e-05, 2.105e-06, -1.274e-07),
    19: (3.964, -4.354e-05, -2.284e-05, 2.052e-06, -8.758e-08),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.742, 0.7, (1.84666, 23.78)),  # 1
    (8.069, 1.369, None),
    (0.0, 8.0, (1.84666, 23.78)),
    (0.0, 0.2, None),
    (15.285, 2.0, (1.6935, 53.18)),  # 5
    (-16.088, 10.942, None),
    (-48.338, 0.6, (1.835, 42.97)),
    (10.664, 0.463, None),
    (-45.792, 0.6, (1.816, 46.56)),
    (6.021, 1.7, (1.84666, 23.78)),  # 10
    (30.291, 0.5, None),
    (0.0, 1.0, None),  # 12: stop
    (5.903, 1.3, (1.68893, 31.15)),
    (9.299, 2.4, None),
    (11.698, 2.4, (1.58313, 59.44)),  # 15
    (-4.781, 0.6, (1.80518, 25.45)),
    (-7.44, 2.743, None),
    (-37.584, 1.2, (1.8211, 24.06)),
    (15.489, 12.231, None),
    (0.0, 2.0, (1.5168, 64.18)),  # 20
    (0.0, 2.495, None),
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

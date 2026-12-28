"""US7626765B2/embodiment-1: zoom lens, 10 elements, 5.45 mm, f/3.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 5.45 / 3.59

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -0.000230888, 1.56575e-05, -1.49918e-06, 5.31091e-08),
    6: (0.0, 7.08552e-05, 1.56575e-05, -1.39612e-06, 5.22513e-08),
    12: (0.0, 0.000198162, -6.26406e-05, 8.67832e-06, -7.28855e-07),
    13: (0.0, 0.000207667, -7.78952e-05, 9.88382e-06, -8.47241e-07),
    15: (0.0, 8.23225e-06, -1.35468e-05, 4.36764e-06, -3.74537e-08),
    20: (0.0, -0.0010171, 2.42048e-05, -4.53297e-06, 1.41064e-07),
    21: (0.0, 0.000136071, 3.74722e-05, -4.34072e-06, 1.04313e-07),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.593, 0.5, (1.95825, 17.8)),  # 1
    (8.88, 1.55, None),
    (0.0, 7.0, (1.77621, 49.4)),
    (0.0, 0.679, None),
    (10.595, 2.021, (1.62518, 58)),  # 5
    (-12.565, 0.5, None),
    (-52.549, 0.45, (1.88815, 40.6)),
    (6.331, 0.897, None),
    (-7.298, 0.821, (1.83944, 42.5)),
    (8.206, 1.566, (1.93323, 20.7)),  # 10
    (-13.514, 6.172, None),
    (6.674, 1.256, (1.83972, 37)),
    (52.624, 1.051, None),
    (0.0, 1.25, None),  # 14: stop
    (8.344, 3.001, (1.62518, 58)),  # 15
    (-3.512, 0.45, (1.93323, 20.7)),
    (-47.631, 1.217, None),
    (-7.024, 0.45, (1.91048, 31.1)),
    (80.101, 4.521, None),
    (12.341, 2.847, (1.52752, 55.5)),  # 20
    (-6.728, 4.752, None),
    (0.0, 1.0, (1.51872, 64)),
    (0.0, 1.12, None),
    (0.0, 0.5, (1.51872, 64)),
    (0.0, 0.99, None),  # 25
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

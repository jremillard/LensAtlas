"""US7755843B2/embodiment-1: projection lens, 15 elements, 8.2 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 8.2 / 1.9

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    7: (0.0, 1.824e-05, -3.213e-08, 3.673e-11, -2.397e-14, 9.314e-18),
    8: (0.0, 9.893e-06, -3.337e-08, 1.024e-11, 1.865e-14, -1.517e-17),
    27: (0.0, -2.433e-05, -4.817e-08, -2.374e-11, -8.921e-13, 2.211e-17),
    28: (0.0, -6.596e-06, -3.374e-08, -6.654e-11, -4.123e-13, -1.73e-16),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.009, 5.8, (1.834, 37.2)),  # 1
    (45.394, 12.968, None),
    (84.627, 5.7, (1.84666, 23.8)),
    (102, 0.6, None),
    (75.93, 3.5, (1.834, 37.2)),  # 5
    (34.114, 8.006, None),
    (136.613, 3.5, (1.52996, 55.8)),
    (29.63, 17.026, None),
    (-54.652, 2.7, (1.6968, 55.5)),
    (77.677, 17.158, None),  # 10
    (222.213, 9.5, (1.834, 37.2)),
    (-87.459, 22.885, None),
    (95.216, 15.0, (1.834, 37.2)),
    (-49.911, 2.5, (1.84666, 23.8)),
    (-160.223, 40.672, None),  # 15
    (-29.741, 1.6, (1.84666, 23.8)),
    (-77.424, 0.6, None),
    (0.0, 3.946, None),  # 18: stop
    (68.747, 4.261, (1.74077, 27.8)),
    (-14.475, 1.5, (1.834, 37.2)),  # 20
    (62.155, 4.655, None),
    (54.696, 6.973, (1.48749, 70.2)),
    (-17.825, 1.5, (1.84666, 23.8)),
    (-39.866, 0.15, None),
    (88.677, 6.367, (1.48749, 70.2)),  # 25
    (-26.695, 0.5, None),
    (-367.912, 4.2, (1.58313, 59.4)),
    (-34.609, 1.0, None),
    (0.0, 27.5, (1.51633, 64.1)),
    (0.0, 9.315, None),  # 30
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

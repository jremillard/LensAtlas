"""US7382548B2/example-2: camera lens, 11 elements, 7.9 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 7.9 / 3.6

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (0.0, 2.9786e-05, 9.5591e-08, -6.326e-10, 1.1066e-11),
    17: (0.0, 0.00046121, 7.451e-06, 2.3644e-07, 6.7327e-09),
    22: (0.0, -0.00014868, 2.7434e-05, -3.0181e-07, 0.0),
    23: (0.0, 0.0010728, 2.1935e-06, 5.349e-07, 0.0),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-21.349, 0.73, (1.97665, 21.99)),  # 1
    (-60.669, 0.15, None),
    (34.14, 2.459, (1.8138, 45.54)),
    (-23.271, 0.5, None),
    (-69.092, 0.6, (1.883, 40.79)),  # 5
    (9.582, 2.052, None),
    (-16.522, 0.6, (1.48749, 70.44)),
    (10.96, 1.641, (1.84666, 23.82)),
    (213.465, 26.788, None),
    (0.0, 0.0, None),  # 10
    (0.0, 0.6, None),  # 11: stop
    (7.725, 4.401, (1.53573, 67.42)),
    (-182.363, 0.102, None),
    (21.482, 3.203, (1.497, 81.61)),
    (-13.529, 0.199, None),  # 15
    (-11.093, 1.565, (1.86769, 31.55)),
    (47.544, 5.5, None),
    (6.395, 2.011, (1.84666, 23.82)),
    (5.394, 2.303, None),
    (-10.677, 0.7, (1.86102, 28.65)),  # 20
    (-22.078, 1.162, None),
    (88.967, 6.042, (1.53048, 55.72)),
    (-6.561, 3.902, None),
    (0.0, 0.8, (1.54426, 69.6)),
    (0.0, 0.1, None),  # 25
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 0.3707, None),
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

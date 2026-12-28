"""US5870228A/table-6: projection lens, 6 elements, 16.699 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 1616.6
STOP = 6
EPD = 16.699 / 3

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4941e-07, -1.6298e-10, 9.7911e-14, 4.6897e-18, -1.2743e-20, 2.1836e-24),
    2: (-0.9, 9.2188e-07, 3.5505e-10, -3.3822e-13, 5.5051e-16, 3.0208e-19, -1.933e-22),
    11: (-1.4, 1.5012e-06, -4.0662e-09, 1.4997e-11, -7.765e-15, -5.8554e-17, 8.224e-20),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (292.8219, 9.0, (1.491756, 57.44)),  # 1
    (28.1642, 120.2437, None),
    (-266.8324, 3.0, (1.713, 53.938853)),
    (33.2578, 9.5, (1.688931, 31.158857)),
    (-259.6141, 53.16168, None),  # 5
    (0.0, 42.0, None),  # 6: stop
    (519.0042, 9.5, (1.487489, 70.441164)),
    (-47.2408, 3.16, (1.80518, 25.43)),
    (-131.0132, 5.87579, None),
    (72.7138, 10.13644, (1.487489, 70.441164)),  # 10
    (-56.1142, 10.0, None),
    (0.0, 102.5, (1.5168, 64.17)),
    (0.0, 3.0, (1.50847, 61.19)),
    (0.0, 1.02121, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = OBJECT_DISTANCE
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
out["bf"] = first_order(lens).img_dist  # for the object at its distance
print(json.dumps(out))

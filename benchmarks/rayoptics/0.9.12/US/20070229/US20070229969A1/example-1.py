"""US20070229969A1/example-1: zoom lens, 18 elements, 16.4 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 16.4 / 3.61

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    7: (0.0, 2.383e-05, -5.0335e-08, 1.7795e-10, -6.5132e-13, 1.6069e-15),
    25: (0.0, 5.4171e-05, 1.3027e-07, -1.4452e-10, 6.9268e-12, 2.553e-14),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (800.109, 2.0, (1.84666, 23.78)),  # 1
    (71.245, 0.01, (1.514, 42.83)),
    (71.245, 6.748, (1.835, 42.98)),
    (-1157.957, 0.15, None),
    (54.727, 4.937, (1.835, 42.98)),  # 5
    (126.408, 1.834, None),
    (110.474, 1.25, (1.76743, 49.48)),
    (12.655, 7.351, None),
    (-28.246, 2.19, (1.80518, 25.46)),
    (-18.235, 0.01, (1.514, 42.83)),  # 10
    (-18.235, 1.0, (1.883, 40.8)),
    (118.256, 0.915, None),
    (48.829, 3.562, (1.76182, 26.61)),
    (-27.195, 1.773, None),
    (-18.148, 1.2, (1.883, 40.8)),  # 15
    (-34.493, 16.744, None),
    (0.0, 0.852, None),  # 17: stop
    (29.796, 1.0, (1.835, 42.98)),
    (17.086, 0.01, (1.514, 42.83)),
    (17.086, 4.024, (1.56883, 56.04)),  # 20
    (-1654.917, 10.106, None),
    (16.419, 6.949, (1.5168, 64.2)),
    (-52.956, 0.98, None),
    (-591.972, 1.685, (1.76743, 49.48)),
    (45.56, 2.536, None),  # 25
    (-772.135, 1.4, (1.90366, 31.32)),
    (21.847, 0.01, (1.514, 42.83)),
    (21.847, 6.748, (1.5168, 64.2)),
    (-21.845, 37.2581, None),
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

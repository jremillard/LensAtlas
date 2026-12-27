"""US9170406B2/example-7: wide-angle lens, 25 elements, 10.35 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 10.35 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-918.6384, 5.753, (1.77598, 50.4)),  # 1
    (40.4747, 18.367, None),
    (69.2592, 3.0, (1.77598, 45.18)),
    (34.6913, 17.834, None),
    (-86.6685, 1.2, (1.81917, 40.98)),  # 5
    (75.3177, 4.258, (1.84661, 23.78)),
    (151.8277, 9.348, None),
    (158.8519, 10.995, (1.55578, 71.42)),
    (-88.9918, 1.0, None),
    (427.186, 13.605, (1.51999, 76.92)),  # 10
    (-115.4242, 4.088, None),
    (175.7585, 2.817, (1.883, 40.76)),
    (55.1736, 14.356, (1.55171, 72.04)),
    (1072.7878, 9.75, None),
    (778.1012, 12.155, (1.43875, 94.93)),  # 15
    (-65.0857, 0.697, None),
    (157.6713, 6.951, (1.43875, 94.93)),
    (-255.0156, 1.79, None),
    (50.2653, 1.777, (1.435, 90)),
    (26.674, 7.165, None),  # 20
    (-107.891, 1.2, (1.72798, 50.09)),
    (49.5968, 9.27, None),
    (83.3361, 3.089, (1.87006, 33.88)),
    (-373.3859, 29.85, None),
    (-41.8771, 1.2, (1.60355, 54.25)),  # 25
    (69.3464, 3.668, (1.87912, 40.09)),
    (-129.1343, 22.86, None),
    (0.0, 0.375, None),  # 28: stop
    (163.2363, 2.926, (1.4556, 86.83)),
    (-120.362, 0.493, None),  # 30
    (83.6336, 2.397, (1.78153, 28.9)),
    (284.1255, 13.587, None),
    (128.1813, 6.538, (1.56576, 69.84)),
    (-27.1261, 1.257, (1.78629, 49.35)),
    (-300.8706, 13.379, None),  # 35
    (76.3254, 5.2, (1.59769, 45.81)),
    (-40.7296, 0.412, None),
    (40.2437, 6.855, (1.68237, 57.38)),
    (-24.7054, 1.2, (1.87828, 35.88)),
    (22.0633, 1.776, None),  # 40
    (41.2058, 7.824, (1.46493, 73.55)),
    (-16.2616, 1.2, (1.87999, 40)),
    (593.496, 1.796, None),
    (143.4591, 8.528, (1.50781, 78.8)),
    (-21.246, 0.0, None),  # 45
    (0.0, 3.7, (1.51633, 64.14)),
    (0.0, 29.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.0922396e-06, -1.9855047e-09, 8.6950674e-13, -2.1835089e-16, 2.6127323e-20),
    3: (0.0, -4.0627394e-06, -1.5400039e-09, 2.989514e-12, -1.5993574e-15, 3.3588147e-19),
    19: (0.0, 1.9524978e-06, 1.8858646e-09, -4.0300064e-12, 1.0604814e-14, -7.8554319e-18),
}  # fmt: skip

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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

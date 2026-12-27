"""US9170406B2/example-6: wide-angle lens, 27 elements, 10.35 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 10.35 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2881.7127, 5.0, (1.77601, 50.4)),  # 1
    (41.0154, 16.391, None),
    (68.8839, 3.0, (1.776, 50.4)),
    (35.8341, 19.853, None),
    (-80.6569, 1.2, (1.88, 30.24)),  # 5
    (72.0998, 5.128, (1.84661, 23.78)),
    (168.6367, 2.447, None),
    (1186.4435, 10.428, (1.55445, 71.62)),
    (178.8809, 0.15, None),
    (152.2708, 13.97, (1.86323, 41.68)),  # 10
    (-80.3257, 1.0, None),
    (223.7125, 14.714, (1.52, 51.25)),
    (-62.7251, 0.15, None),
    (-62.1694, 1.2, (1.88, 36.8)),
    (-185.0767, 0.15, None),  # 15
    (125.9052, 2.523, (1.883, 40.76)),
    (59.5392, 12.575, (1.53164, 75.13)),
    (-2260.3404, 8.64, None),
    (-2260.3759, 10.977, (1.43875, 94.93)),
    (-66.266, 0.15, None),  # 20
    (203.9415, 6.158, (1.43875, 94.93)),
    (-217.5835, 1.5, None),
    (52.9652, 1.2, (1.435, 90)),
    (25.7985, 8.426, None),
    (-118.9549, 1.2, (1.69022, 55.66)),  # 25
    (48.6755, 12.05, None),
    (90.495, 3.021, (1.88, 40)),
    (-393.6471, 30.38, None),
    (-41.7319, 1.2, (1.61114, 55.57)),
    (70.0636, 3.563, (1.88, 40)),  # 30
    (-122.8635, 22.95, None),
    (0.0, 0.15, None),  # 32: stop
    (165.9248, 2.509, (1.44534, 88.41)),
    (-119.6631, 0.15, None),
    (85.4515, 1.971, (1.76411, 26.99)),  # 35
    (281.7325, 13.377, None),
    (127.0634, 5.501, (1.57519, 68.43)),
    (-27.1609, 1.2, (1.78096, 49.9)),
    (-300.2986, 13.177, None),
    (75.835, 4.978, (1.61179, 55.42)),  # 40
    (-40.9206, 0.15, None),
    (40.1849, 6.762, (1.67389, 57.81)),
    (-24.5058, 1.2, (1.88, 40)),
    (22.1725, 1.615, None),
    (41.1846, 7.718, (1.47495, 83.85)),  # 45
    (-16.2486, 1.2, (1.88, 40)),
    (579.245, 2.262, None),
    (150.9116, 8.6, (1.51056, 78.38)),
    (-21.4092, 0.0, None),
    (0.0, 3.7, (1.51633, 64.14)),  # 50
    (0.0, 29.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.1157919e-06, -1.9610931e-09, 8.6245912e-13, -2.1826605e-16, 2.6613495e-20),
    3: (0.0, -3.5540553e-06, -1.5381148e-09, 2.9656692e-12, -1.6143406e-15, 3.2435081e-19),
    23: (0.0, 2.3229255e-06, 1.8862781e-09, -4.015933e-12, 1.0606349e-14, -7.854633e-18),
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

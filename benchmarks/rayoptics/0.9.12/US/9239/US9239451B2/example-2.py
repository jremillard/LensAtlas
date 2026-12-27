"""US9239451B2/example-2: camera lens, 29 elements, 8.45 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 8.45 / 1.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-24990.6438, 4.4, (1.8044, 39.59)),  # 1
    (338.7415, 1.8, None),
    (334.8764, 27.84, (1.43387, 95.2)),
    (-514.355, 28.43, None),
    (348.6049, 20.8, (1.43387, 95.2)),  # 5
    (-1261.5823, 0.1, None),
    (228.1998, 19.13, (1.43387, 95.2)),
    (994.3564, 0.98, None),
    (196.8548, 12.36, (1.43875, 94.93)),
    (355.3698, 1.75, None),  # 10
    (22492.6811, 1.8, (1.90366, 31.32)),
    (-11034.3063, 0.11, None),
    (-1867.9235, 1.8, (2.001, 29.13)),
    (52.2998, 5.48, None),
    (-195.116, 1.75, (1.816, 46.62)),  # 15
    (47.7113, 9.16, (1.80809, 22.76)),
    (-68.5316, 1.21, None),
    (-49.3654, 4.24, (1.92286, 18.9)),
    (-31.7728, 1.75, (1.883, 40.76)),
    (79.4738, 6.81, None),  # 20
    (180.1233, 3.96, (1.43875, 94.93)),
    (-253.8428, 283.24, None),
    (-449.2918, 5.93, (1.497, 81.54)),
    (-117.2616, 3.82, None),
    (259.6259, 14.92, (1.56908, 71.3)),  # 25
    (-90.0753, 2.0, (1.84666, 23.78)),
    (-289.8374, 0.1, None),
    (199.3276, 12.59, (1.59522, 67.74)),
    (-155.521, 0.37, None),
    (225.3173, 7.82, (1.43875, 94.93)),  # 30
    (-269.5065, 0.97, None),
    (0.0, 4.85, None),  # 32: stop
    (-85.6715, 1.8, (1.7725, 49.6)),
    (84.7769, 0.01, None),
    (45.5871, 3.36, (1.48749, 70.23)),  # 35
    (73.1931, 10.69, None),
    (131.5986, 1.81, (1.804, 46.58)),
    (56.5934, 11.08, (1.80518, 25.43)),
    (-40.8813, 1.8, (1.883, 40.76)),
    (-1868.5644, 17.6, None),  # 40
    (1242.7357, 1.8, (1.48749, 70.23)),
    (74.9502, 6.92, None),
    (-119.9992, 1.8, (1.883, 40.76)),
    (57.5304, 0.01, None),
    (56.8065, 7.98, (1.59522, 67.74)),  # 45
    (-53.3329, 5.91, None),
    (75.2641, 8.54, (1.603, 65.44)),
    (-40.7288, 1.8, (1.84666, 23.78)),
    (-63.1718, 6.17, None),
    (58.5685, 1.8, (1.883, 40.76)),  # 50
    (26.9873, 6.22, (1.51633, 64.14)),
    (447.2821, 0.0, None),
    (0.0, 33.0, (1.60863, 46.6)),
    (0.0, 13.2, (1.51633, 64.14)),
    (0.0, 18.02, None),  # 55
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    11: (-3.6115197, -2.3491619e-06, 1.9999604e-06, -4.9658964e-07, 7.0270619e-08, -5.5930423e-09, 2.582621e-10, -6.3948162e-12, 6.549391e-14),
    21: (96.787837, 1.4807564e-05, -2.4854459e-06, 8.4719723e-07, -9.354095e-08, 5.8189682e-09, -2.119061e-10, 4.1073674e-12, -3.3639856e-14),
    31: (-73.460702, 8.879669e-07, -3.5279059e-07, 2.4524433e-08, -1.5696037e-09, 7.5332586e-11, -1.9946721e-12, 2.709603e-14, -1.4850806e-16),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

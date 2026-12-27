"""US9239451B2/example-4: camera lens, 30 elements, 8.5 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 8.5 / 1.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-32015.9173, 4.4, (1.8044, 39.59)),  # 1
    (336.832, 1.8, None),
    (332.5927, 27.27, (1.43387, 95.2)),
    (-502.5472, 28.42, None),
    (349.1751, 20.67, (1.43387, 95.2)),  # 5
    (-1298.2928, 0.1, None),
    (223.1977, 19.4, (1.43387, 95.2)),
    (940.4607, 0.98, None),
    (199.085, 12.36, (1.43875, 94.93)),
    (363.7214, 1.71, None),  # 10
    (23509.3029, 1.8, (1.90366, 31.32)),
    (5891.7196, 1.3, None),
    (-1061.8625, 1.8, (2.001, 29.13)),
    (52.4133, 5.44, None),
    (-200.4391, 1.75, (1.816, 46.62)),  # 15
    (48.5837, 9.04, (1.80809, 22.76)),
    (-68.4975, 1.22, None),
    (-49.3168, 4.31, (1.92286, 18.9)),
    (-31.5053, 1.75, (1.883, 40.76)),
    (82.3336, 6.0, None),  # 20
    (171.1337, 4.02, (1.43875, 94.93)),
    (-250.1523, 283.73, None),
    (-462.5572, 6.09, (1.497, 81.54)),
    (-117.5227, 4.1, None),
    (257.6738, 14.81, (1.56908, 71.3)),  # 25
    (-93.1536, 2.0, (1.84666, 23.78)),
    (-314.7733, 0.1, None),
    (197.3359, 12.93, (1.59522, 67.74)),
    (-158.3528, 0.1, None),
    (247.412, 7.44, (1.43875, 94.93)),  # 30
    (-257.975, 0.96, None),
    (0.0, 4.84, None),  # 32: stop
    (-94.9719, 1.8, (1.883, 40.76)),
    (113.4234, 0.01, None),
    (48.8699, 3.01, (1.48749, 70.23)),  # 35
    (73.898, 8.09, None),
    (120.5472, 1.8, (1.804, 46.58)),
    (41.8711, 11.16, (1.80518, 25.43)),
    (-52.9094, 1.8, (1.83481, 42.71)),
    (357.423, 18.34, None),  # 40
    (201.9901, 1.8, (1.48749, 70.23)),
    (59.9549, 6.79, None),
    (135.0658, 4.94, (1.59522, 67.74)),
    (-67.9311, 1.88, None),
    (-43.3067, 1.8, (1.883, 40.76)),  # 45
    (129.7059, 2.02, None),
    (240.5183, 5.54, (1.61772, 49.81)),
    (-54.1477, 2.0, None),
    (107.0202, 7.66, (1.59522, 67.74)),
    (-42.8989, 1.8, (1.92286, 18.9)),  # 50
    (-54.4586, 6.9, None),
    (66.8428, 2.05, (1.883, 40.76)),
    (26.3973, 7.47, (1.48749, 70.23)),
    (-231.4198, 0.0, None),
    (0.0, 33.0, (1.60863, 46.6)),  # 55
    (0.0, 13.2, (1.51633, 64.14)),
    (0.0, 17.13, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    11: (-149379661.0, -2.595513e-06, 1.9393466e-06, -4.1702086e-07, 5.3554589e-08, -3.9303974e-09, 1.7050063e-10, -4.0245615e-12, 3.9814224e-14),
    21: (38.467435, 1.189639e-05, -2.3162542e-06, 8.426641e-07, -1.0037148e-07, 6.8426057e-09, -2.8401432e-10, 6.5991057e-12, -6.8590093e-14),
    31: (-74.045921, 5.301987e-07, -3.4907408e-07, 1.5314013e-08, -8.3503176e-10, 4.6104747e-11, -1.3273981e-12, 1.8811278e-14, -1.0541161e-16),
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

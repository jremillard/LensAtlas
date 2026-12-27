"""US9170406B2/example-3: wide-angle lens, 27 elements, 10.35 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 10.35 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2374.3052, 5.437, (1.77293, 50.71)),  # 1
    (40.2353, 17.04, None),
    (66.1297, 3.125, (1.77601, 47.74)),
    (33.8729, 19.438, None),
    (-79.0491, 1.2, (1.87002, 36.81)),  # 5
    (71.254, 4.711, (1.84661, 23.78)),
    (169.92, 1.896, None),
    (705.798, 8.632, (1.59522, 64.68)),
    (197.7096, 1.013, None),
    (133.6683, 12.947, (1.74576, 53.21)),  # 10
    (-80.7878, 1.0, None),
    (165.7051, 1.269, (1.84455, 32.5)),
    (61.636, 0.215, None),
    (62.7071, 14.854, (1.47546, 62.49)),
    (-298.4136, 1.047, None),  # 15
    (120.6982, 2.287, (1.883, 40.76)),
    (63.2924, 13.688, (1.59067, 56.02)),
    (-1194.0623, 9.8, None),
    (-924.0384, 11.824, (1.43875, 94.93)),
    (-65.3246, 0.277, None),  # 20
    (197.97, 5.786, (1.43875, 94.93)),
    (-219.4695, 1.52, None),
    (51.4164, 1.2, (1.435, 90)),
    (26.4867, 7.089, None),
    (-134.0658, 1.2, (1.73626, 50.76)),  # 25
    (48.6287, 10.31, None),
    (87.4019, 2.954, (1.86811, 37.93)),
    (-400.6474, 29.94, None),
    (-41.2864, 1.2, (1.61675, 56.04)),
    (69.6918, 3.651, (1.88, 38.68)),  # 30
    (-125.3908, 22.61, None),
    (0.0, 0.15, None),  # 32: stop
    (166.9805, 2.756, (1.45684, 86.42)),
    (-118.6083, 0.206, None),
    (86.2647, 2.389, (1.73914, 28.27)),  # 35
    (329.6015, 13.751, None),
    (123.7452, 6.548, (1.57517, 67.06)),
    (-27.3218, 1.449, (1.7644, 51.56)),
    (-266.5849, 13.277, None),
    (68.6267, 5.863, (1.56463, 63.16)),  # 40
    (-40.9213, 0.571, None),
    (42.3044, 6.627, (1.6613, 58.44)),
    (-24.5471, 1.201, (1.87987, 38.69)),
    (22.4397, 1.78, None),
    (42.1186, 8.13, (1.48214, 71.53)),  # 45
    (-16.2717, 1.2, (1.87996, 38.46)),
    (1404.957, 2.273, None),
    (167.3605, 8.44, (1.50962, 78.52)),
    (-21.5947, 0.0, None),
    (0.0, 3.7, (1.51633, 64.14)),  # 50
    (0.0, 29.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.190148e-06, -2.0607073e-09, 9.5545699e-13, -2.5439388e-16, 3.2502671e-20),
    3: (0.0, -3.9693863e-06, -1.4183614e-09, 2.8040654e-12, -1.4752943e-15, 2.9401489e-19),
    23: (0.0, 1.9894944e-06, 1.7445006e-09, -4.0684101e-12, 1.0573339e-14, -7.8732199e-18),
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

"""US9170406B2/example-1: wide-angle lens, 27 elements, 10.35 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 10.35 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5602.7274, 5.0, (1.77601, 50.4)),  # 1
    (40.4848, 16.205, None),
    (67.2691, 3.0, (1.776, 50.4)),
    (34.5909, 19.904, None),
    (-76.7892, 1.2, (1.86165, 33.6)),  # 5
    (70.5763, 5.115, (1.84661, 23.78)),
    (167.1611, 2.222, None),
    (822.973, 10.153, (1.58795, 66.47)),
    (176.2727, 0.15, None),
    (148.389, 14.049, (1.83649, 44.35)),  # 10
    (-76.0777, 1.0, None),
    (263.4512, 14.276, (1.52, 51.25)),
    (-59.8683, 0.15, None),
    (-59.3451, 1.2, (1.88, 33.75)),
    (-172.9761, 0.15, None),  # 15
    (128.7144, 2.141, (1.883, 40.76)),
    (60.0184, 12.809, (1.53185, 63.5)),
    (-803.1206, 8.33, None),
    (-803.1625, 10.856, (1.43875, 94.93)),
    (-63.8762, 0.15, None),  # 20
    (203.7122, 6.289, (1.43875, 94.93)),
    (-208.6602, 1.5, None),
    (52.6051, 1.2, (1.45559, 86.83)),
    (26.2262, 8.148, None),
    (-137.3792, 1.2, (1.71266, 51.2)),  # 25
    (48.3461, 11.85, None),
    (89.9601, 3.182, (1.88, 38.3)),
    (-403.7189, 31.13, None),
    (-41.6774, 1.2, (1.60849, 56.1)),
    (69.7333, 3.629, (1.88, 39.53)),  # 30
    (-123.1276, 23.41, None),
    (0.0, 0.15, None),  # 32: stop
    (170.3581, 2.548, (1.435, 90)),
    (-119.2921, 0.15, None),
    (87.7077, 2.051, (1.72679, 28.66)),  # 35
    (315.3829, 14.27, None),
    (124.4745, 5.781, (1.56453, 70.07)),
    (-27.297, 1.2, (1.76492, 51.51)),
    (-270.713, 13.585, None),
    (68.796, 5.25, (1.58441, 59.67)),  # 40
    (-41.1022, 0.15, None),
    (42.0689, 6.86, (1.68243, 57.38)),
    (-24.552, 1.2, (1.88, 40)),
    (22.4208, 1.66, None),
    (42.0909, 7.883, (1.48265, 71.47)),  # 45
    (-16.2387, 1.2, (1.87999, 40)),
    (1448.9, 2.456, None),
    (167.9587, 8.61, (1.49815, 80.28)),
    (-21.6331, 0.0, None),
    (0.0, 3.7, (1.51633, 64.14)),  # 50
    (0.0, 29.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.2557094e-06, -2.0937132e-09, 9.644711e-13, -2.5448289e-16, 3.2618475e-20),
    3: (0.0, -3.8138334e-06, -1.4330918e-09, 2.8045407e-12, -1.4784549e-15, 2.9142297e-19),
    23: (0.0, 2.1966624e-06, 1.8606952e-09, -4.0575053e-12, 1.0574082e-14, -7.8732439e-18),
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

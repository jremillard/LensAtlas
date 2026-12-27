"""US12287457B2/example-10: camera lens, 17 elements, 32.032 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 32.032 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-198.0557, 2.0, (1.95906, 17.47)),  # 1
    (51.79154, 10.0, None),
    (-61.60893, 1.86, (1.738, 32.33)),
    (57.8186, 11.903, (2.00069, 25.46)),
    (-92.70808, 0.1, None),  # 5
    (98.13867, 8.0, (1.95906, 17.47)),
    (-109.33134, 0.279, None),
    (-97.29052, 1.6, (1.80518, 25.42)),
    (82.01343, 1.553, None),
    (132.36119, 11.911, (1.6516, 58.55)),  # 10
    (-45.0799, 2.0, (1.69895, 30.13)),
    (-153.2198, 0.1, None),
    (89.53845, 5.578, (1.6968, 55.53)),
    (-1425.83483, 0.01, None),
    (50.07892, 4.697, (1.7725, 49.6)),  # 15
    (89.01209, 0.25, None),
    (30.3079, 11.5, (1.816, 46.62)),
    (299.78356, 1.01, (1.69895, 30.13)),
    (51.07743, 0.693, None),
    (65.03714, 1.3, (1.8, 29.84)),  # 20
    (19.10902, 7.0, None),
    (0.0, 8.946, None),  # 22: stop
    (-24.84133, 1.7, (1.8061, 40.73)),
    (-43.76209, 0.1, None),
    (107.95598, 7.4, (1.816, 46.62)),  # 25
    (-17.70538, 1.22, (1.78472, 25.68)),
    (56.53761, 7.6, (1.883, 39.22)),
    (-32.29418, 1.5, None),
    (180.0, 1.4, (1.9165, 31.6)),
    (200.0, 11.0, None),  # 30
    (0.0, 2.15, (1.54763, 54.98)),
    (0.0, 1.31, None),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 1.122, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    23: (0.0, 4.5607461e-05, 1.1181524e-05, -3.0792745e-06, 2.3124432e-07, 2.128356e-08, -3.2283627e-09, -4.6935616e-11, -2.5204722e-11, 5.4993438e-12, 5.8716329e-13, -1.1569406e-13, -1.3487895e-15, 8.4031933e-16, -1.94737e-17, -2.0411231e-18, 8.7644939e-20, -3.3578339e-22),
    24: (0.0, 5.8759869e-05, 9.370854e-06, -2.7067386e-06, 1.4621555e-07, 6.4583352e-08, -1.0878003e-08, -6.8688388e-10, 2.7068788e-10, -3.536863e-12, -3.5392498e-12, 1.6804859e-13, 2.5765486e-14, -1.7423017e-15, -9.8736729e-17, 8.0263862e-18, 1.5551676e-19, -1.42444e-20),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

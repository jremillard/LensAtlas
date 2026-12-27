"""US11061207B2/example-5: camera lens, 18 elements, 85.93 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 85.93 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (79.702, 7.08, (2.00069, 25.46)),  # 1
    (208.1927, 1.61, None),
    (323.7795, 5.56, (1.497, 81.54)),
    (-255.352, 0.15, None),
    (-586.837, 2.0, (1.53172, 48.84)),  # 5
    (46.0647, 6.29, None),
    (133.7775, 6.15, (1.90043, 37.37)),
    (-175.7443, 0.9, None),
    (-119.2966, 1.79, (1.74077, 27.79)),
    (48.0665, 5.63, (1.883, 40.76)),  # 10
    (97.2389, 5.0, None),
    (0.0, 21.3, None),  # 12: stop
    (118.3626, 3.69, (2.00069, 25.46)),
    (919.1593, 0.15, None),
    (155.4376, 12.12, (1.497, 81.54)),  # 15
    (-43.2257, 1.57, (1.69895, 30.13)),
    (94.6669, 13.02, None),
    (-34.9995, 1.69, (1.51742, 52.43)),
    (-113.9765, 7.5, (1.90043, 37.37)),
    (-47.1389, 0.5, None),  # 20
    (118.903, 10.17, (1.497, 81.54)),
    (-79.7618, 1.75, None),
    (110.4691, 11.5, (1.497, 81.54)),
    (-71.3599, 1.75, (1.76182, 26.52)),
    (-610.8861, 0.1, None),  # 25
    (128.3419, 6.49, (2.00272, 19.32)),
    (-185.1127, 0.15, None),
    (-632.8778, 1.66, (1.6727, 32.1)),
    (36.9776, 3.82, (1.788, 47.37)),
    (42.9226, 5.0, None),  # 30
    (62.2822, 3.5, (1.80139, 45.45)),
    (58.028, 33.36, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    31: (0.0, -4.8848629e-06, -5.9531555e-08, -1.6911446e-09, -2.7509559e-11, -6.9194162e-14, 1.567654e-14, 8.3339774e-16, 3.1764446e-17, 1.0632094e-18, 3.2780718e-20, 9.2335503e-22, 2.1895632e-23, 2.9578202e-25, -1.0820804e-26, -1.3221125e-27, -8.815166e-29, -4.9461406e-30),
    32: (0.0, -3.504056e-06, -9.4650882e-08, -6.3778403e-10, 4.9226155e-12, 4.333397e-13, 1.8470639e-14, 7.1468814e-16, 2.6700833e-17, 9.676248e-19, 3.3475808e-20, 1.0843706e-21, 3.1342021e-23, 6.9434672e-25, 1.7690852e-27, -1.1520714e-27, -1.0410652e-28, -6.9084035e-30),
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

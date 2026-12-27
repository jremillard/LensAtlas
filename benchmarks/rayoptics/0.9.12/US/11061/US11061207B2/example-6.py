"""US11061207B2/example-6: camera lens, 18 elements, 88.77 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 88.77 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (106.7845, 6.18, (2.00272, 19.32)),  # 1
    (399.0308, 0.15, None),
    (56.4233, 5.0, (1.497, 81.54)),
    (80.6266, 3.14, None),
    (147.2669, 2.0, (1.62588, 35.7)),  # 5
    (48.5271, 7.3, None),
    (359.3174, 4.72, (1.8707, 40.73)),
    (-146.2927, 1.71, (1.89286, 20.36)),
    (87.0089, 3.8, (1.90366, 31.31)),
    (218.6924, 4.0, None),  # 10
    (0.0, 19.92, None),  # 11: stop
    (65.8202, 4.5, (2.00272, 19.32)),
    (178.7695, 0.15, None),
    (62.6973, 8.51, (1.4139, 100.82)),
    (-132.5748, 1.5, (1.74077, 27.79)),  # 15
    (50.619, 11.86, None),
    (-36.4145, 2.64, (1.80809, 22.76)),
    (195.9083, 9.22, (1.67003, 47.23)),
    (-55.6527, 0.15, None),
    (-225.1532, 4.89, (1.98613, 16.48)),  # 20
    (-74.5255, 0.15, None),
    (127.3053, 9.65, (1.497, 81.54)),
    (-86.5913, 1.75, None),
    (75.1724, 8.7, (1.816, 46.62)),
    (-310.6693, 0.1, None),  # 25
    (-6875.4505, 1.76, (1.673, 38.26)),
    (60.5897, 4.09, (2.001, 29.13)),
    (112.1781, 0.57, None),
    (123.7685, 2.67, (1.69895, 30.13)),
    (43.268, 5.89, None),  # 30
    (127.8782, 2.09, (1.80139, 45.45)),
    (83.2315, 33.37, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    31: (0.0, -3.1272446e-06, -1.3711463e-09, -1.209313e-09, 6.3897283e-13, 5.2782696e-13, 8.5611223e-15, -8.8801344e-17, -3.8681636e-18, 2.1089784e-19, 2.3574859e-20, 1.1249124e-21, 3.2188386e-23, 2.2554743e-25, -3.7019799e-26, -2.5575427e-27, -7.8644346e-29, 1.747173e-30),
    32: (0.0, -9.1735147e-07, -5.4182198e-08, 1.7073127e-09, 6.6513112e-14, -7.469166e-13, -5.1247042e-15, 6.8981422e-16, 3.626329e-17, 7.9594354e-19, 1.0312891e-20, -2.6184565e-22, -1.6985732e-23, -2.5468088e-25, 2.2647029e-26, 1.7235093e-27, 1.9765753e-29, -6.361919e-30),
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

"""US12287457B2/example-4: camera lens, 17 elements, 32.031 mm, f/1.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 32.031 / 1.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-170.42205, 2.0, (1.95906, 17.47)),  # 1
    (50.93126, 10.0, None),
    (-62.89963, 1.86, (1.738, 32.33)),
    (63.23471, 12.479, (2.00069, 25.46)),
    (-85.62329, 0.1, None),  # 5
    (98.56677, 8.0, (1.95906, 17.47)),
    (-121.79029, 0.477, None),
    (-118.43196, 1.6, (1.80518, 25.42)),
    (80.6537, 1.155, None),
    (111.3953, 10.914, (1.6516, 58.55)),  # 10
    (-53.88195, 2.0, (1.69895, 30.13)),
    (-187.46939, 0.1, None),
    (77.0949, 5.219, (1.6968, 55.53)),
    (430.48603, 0.01, None),
    (45.95146, 4.706, (1.7725, 49.6)),  # 15
    (76.46363, 0.25, None),
    (32.61413, 11.699, (1.816, 46.62)),
    (-148.26374, 1.01, (1.69895, 30.13)),
    (58.93531, 0.528, None),
    (72.9341, 1.3, (1.8, 29.84)),  # 20
    (20.09516, 7.0, None),
    (0.0, 8.784, None),  # 22: stop
    (-15.1579, 1.7, (1.8061, 40.73)),
    (-20.92915, 0.1, None),
    (98.17592, 7.4, (1.816, 46.62)),  # 25
    (-20.50642, 1.22, (1.78472, 25.68)),
    (51.14074, 7.6, (1.883, 39.22)),
    (-29.09669, 1.5, None),
    (-96.04384, 1.3, (1.89286, 20.36)),
    (-204.55708, 11.0, None),  # 30
    (0.0, 2.15, (1.54763, 54.98)),
    (0.0, 1.31, None),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 1.12, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    23: (0.0, 1.3211887e-04, 1.1634328e-05, -2.9087313e-06, 2.2227009e-07, 2.0727705e-08, -3.2564526e-09, -4.7536117e-11, -2.5124386e-11, 5.5141964e-12, 5.8876373e-13, -1.1569406e-13, -1.3487895e-15, 8.4031933e-16, -1.94737e-17, -2.0411231e-18, 8.7644939e-20, -3.519495e-22),
    24: (0.0, 1.2050752e-04, 1.1221955e-05, -2.7613273e-06, 1.465835e-07, 6.4386926e-08, -1.0901974e-08, -6.8694012e-10, 2.7059934e-10, -3.5423643e-12, -3.539661e-12, 1.6811758e-13, 2.577029e-14, -1.7421479e-15, -9.8711547e-17, 8.0324338e-18, 1.5542646e-19, -1.4295009e-20),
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

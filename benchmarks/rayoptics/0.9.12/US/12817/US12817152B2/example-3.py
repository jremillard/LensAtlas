"""US12817152B2/example-3: camera lens, 9 elements, 50.911 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 50.911 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.89571, 1.01, (1.80809, 22.76)),  # 1
    (11.53053, 3.196, (1.883, 39.22)),
    (28.06364, 1.623, None),
    (0.0, 2.282, None),  # 4: stop
    (-218.63323, 2.0, (1.801, 34.97)),  # 5
    (9.72911, 3.116, (1.497, 81.54)),
    (-72.45726, 0.5, None),
    (32.17903, 1.84, (1.95375, 32.32)),
    (-181.86065, 1.01, (1.51633, 64.14)),
    (32.71795, 10.273, None),  # 10
    (-10.88741, 1.531, (1.51633, 64.06)),
    (-17.38213, 2.0, None),
    (-33.34231, 1.2, (1.51742, 52.19)),
    (-66.78444, 0.5, None),
    (-358551.77767, 4.268, (2.001, 29.13)),  # 15
    (-70.67099, 13.673, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, -1.4272788e-04, 4.5775275e-05, -4.2457107e-06, -1.3675927e-07, 3.1190028e-08, 2.6913736e-09, -6.2367099e-11, -2.303881e-11, -2.1218507e-12, 1.3121289e-13, 1.4537827e-14, 9.4327119e-16, 1.7400649e-17, 2.7981814e-18, -7.2125867e-19, -2.8067262e-19, 2.3523357e-20),
    12: (0.0, -9.0347068e-05, 2.023397e-05, -1.6463777e-06, -1.3141754e-08, 7.2716265e-09, 3.5481615e-10, -3.7589068e-11, 4.6851638e-14, -1.5445871e-13, -6.4297081e-15, 7.7763996e-16, 1.2418402e-16, 6.1680941e-18, -2.8410228e-19, -6.8967984e-20, -4.3899327e-21, 4.7260388e-22),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

"""US9575295B2/example-4: camera lens, 12 elements, 6.29 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 6.29 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (118.9514, 1.11, (1.91082, 35.25)),  # 1
    (34.1809, 6.848, (1.59282, 68.63)),
    (-262.5234, 0.1, None),
    (33.0235, 4.8083, (1.6968, 55.53)),
    (147.2183, 0.3998, None),  # 5
    (50.7463, 0.7, (1.85135, 40.1)),
    (7.0323, 5.2, None),
    (-20.2361, 0.7, (1.881, 40.14)),
    (383.885, 0.1, None),
    (27.0189, 2.1998, (1.95906, 17.47)),  # 10
    (-82.7255, 20.9634, None),
    (0.0, 2.3, None),  # 12: stop
    (11.544, 3.5, (1.8061, 40.73)),
    (74.0108, 0.1, None),
    (14.2491, 3.274, (1.497, 81.54)),  # 15
    (-79.735, 0.5, (1.80518, 25.42)),
    (8.1859, 1.75, None),
    (12.0576, 4.3389, (1.55332, 71.68)),
    (-11.1797, 4.2302, None),
    (50.4826, 0.7, (1.6968, 55.46)),  # 20
    (11.1595, 2.2749, None),
    (168.0488, 3.4568, (1.73077, 40.5)),
    (-23.9873, 2.0, None),
    (0.0, 1.5, (1.5168, 64.2)),
    (0.0, 1.07, None),  # 25
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    6: (0.0, 1.2825304e-05, -7.8085058e-06, -1.7786262e-06, 3.6678329e-07, -1.2927649e-08, -5.4536453e-10, -5.7205077e-11, 1.2522615e-11, -5.0198804e-13),
    7: (-1.23349809, 2.708619e-04, 5.4702442e-05, -2.8122511e-05, 5.2355782e-06, -7.1954727e-08, -7.6695831e-08, -2.7421191e-10, 1.759948e-09, -1.239598e-10),
    13: (0.0, -1.2622651e-04, 2.1794843e-05, -4.0880463e-06, -1.052732e-07, 1.5888733e-07, -3.6233252e-09, -4.6621623e-09, 6.3978275e-10, -1.5195562e-11),
    14: (0.0, -1.3962311e-04, 3.3183902e-05, -4.0273441e-06, 2.4346957e-07, -5.6599627e-09, 1.5266823e-08, 2.3893256e-09, -1.2695238e-09, 1.2502278e-10),
    18: (0.0, -4.147199e-04, 3.9635342e-05, -9.6823531e-06, 1.3151805e-06, 1.168732e-07, -6.6017591e-08, 6.4438433e-09, 0.0, 0.0),
    19: (0.0, -2.2698395e-05, 1.4286123e-06, 1.7262095e-06, -9.2435001e-07, -1.0569312e-07, 5.0538828e-08, -5.0218638e-09, 0.0, 0.0),
    20: (0.0, -1.0217377e-03, 7.32009e-05, 2.7085958e-05, 5.6063553e-07, -6.9262902e-07, -1.048301e-07, 2.359407e-08, 0.0, 0.0),
    21: (0.0, -1.1927193e-03, 1.1356867e-04, 1.2963287e-05, 2.7050713e-06, -8.9891623e-08, -3.5367283e-07, 4.8554158e-08, 0.0, 0.0),
    22: (0.0, -9.3994838e-05, -2.4112095e-11, -8.1920008e-07, -1.2246957e-06, 2.0315204e-08, 3.4554389e-08, -4.6123582e-09, 0.0, 0.0),
    23: (0.0, 3.7545164e-04, -7.3964773e-05, 2.6692327e-06, 2.9382396e-07, -1.1992433e-07, -2.336676e-08, 3.3112825e-09, 0.0, 0.0),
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

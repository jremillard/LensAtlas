"""US9632289B2/example-5: camera lens, 13 elements, 51.49 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 51.49 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (179.8497, 1.25, (1.92286, 18.9)),  # 1
    (28.548, 5.56, (1.59522, 67.74)),
    (-58.7519, 0.1, None),
    (25.3543, 4.0, (1.7725, 49.47)),
    (-442.9125, 1.6, None),  # 5
    (-85.0581, 1.1, (1.83441, 37.28)),
    (20.0, 2.44, None),
    (-77.2269, 0.94, (1.48749, 70.23)),
    (22.9413, 2.3, (2.00272, 19.32)),
    (41.1307, 9.36, None),  # 10
    (44.8117, 3.3, (1.94595, 17.98)),
    (-111.4703, 2.87, None),
    (0.0, 11.49, None),  # 13: stop
    (-39.6602, 0.95, (1.84666, 23.78)),
    (28.0205, 3.82, (1.6968, 55.53)),  # 15
    (-42.7659, 0.1, None),
    (193.0801, 2.51, (1.883, 40.76)),
    (-51.9041, 4.66, None),
    (50.9718, 2.25, (2.001, 29.13)),
    (262.2396, 1.9, None),  # 20
    (-68.9635, 1.0, (1.84666, 23.78)),
    (22.457, 2.12, None),
    (25.2211, 3.9, (1.63854, 55.38)),
    (200.0, 1.0, None),
    (0.0, 1.22, (1.5168, 64.2)),  # 25
    (0.0, 23.56, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    4: (-0.48661455, 6.611039e-06, -8.0283059e-06, 3.6249458e-06, -5.1415724e-07, -1.5062908e-07, 7.9288876e-08, -1.5293846e-08, 1.5379783e-09, -8.2719682e-11, 4.084703e-12, -5.7576345e-13, 6.1591231e-14, -3.0889652e-15, 5.9154442e-17),
    7: (-1.034263276, 1.1803026e-05, -1.10861e-06, 2.0576555e-06, -9.7101011e-08, -1.5395276e-08, -5.2136672e-11, 1.306642e-10, 1.6183771e-11, -8.3208974e-13, -9.1211905e-14, 0.0, 0.0, 0.0, 0.0),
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

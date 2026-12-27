"""US9063320B2/embodiment-6: miniature camera lens, 6 elements, 7.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.55 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.337, 1.395, (1.544, 56.11)),  # 1
    (-67.701, 0.05, None),
    (0.0, 0.15, None),  # 3: stop
    (7.379, 0.58, (1.651, 21.54)),
    (3.29, 0.64, None),  # 5
    (-38.072, 0.55, (1.544, 56.11)),
    (-41.132, 0.043, None),
    (7.079, 0.695, (1.544, 56.11)),
    (10.065, 0.663, None),
    (-18.273, 1.557, (1.531, 55.75)),  # 10
    (-1.841, 0.234, None),
    (-7.205, 0.9, (1.544, 56.11)),
    (2.362, 0.537, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.394, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.6654e-04, -3.4471e-05, 4.4125e-05, 2.0032e-06, 0.0, 0.0),
    2: (0.0, -3.9715e-03, 3.7979e-03, -7.503e-04, 4.8554e-05, 0.0, 0.0),
    4: (0.0, -2.407e-02, 1.0138e-02, -2.2174e-03, 1.655e-04, 0.0, 0.0),
    5: (0.0, -2.5347e-02, 8.8856e-03, -1.9425e-03, 1.6922e-04, 0.0, 0.0),
    8: (0.0, -1.2824e-02, 2.6316e-04, 1.9175e-04, -3.2604e-05, 0.0, 0.0),
    9: (0.0, -1.1346e-02, -1.0104e-04, 5.338e-05, -9.1268e-06, 0.0, 0.0),
    10: (0.0, -5.8678e-03, -1.3478e-04, -6.3827e-04, 1.2626e-04, -1.2268e-05, 0.0),
    11: (-5.1027, -1.3262e-02, 1.9447e-03, -3.8884e-04, 3.205e-05, -1.2964e-07, 0.0),
    12: (-86.41, -1.6075e-02, 9.8423e-04, 3.7361e-05, -3.4192e-06, 4.9999e-08, 0.0),
    13: (-8.7169, -1.0201e-02, 1.0842e-03, -1.0755e-04, 6.2678e-06, -2.1409e-07, 3.6374e-09),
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

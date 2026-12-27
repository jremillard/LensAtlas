"""US12596240B2/embodiment-3: camera lens, 7 elements, 11.598 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 11.598 / 3.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.0, 0.706, (1.5731, 37.65)),  # 1
    (-10.173, 0.993, None),
    (-8.056, 0.3, (1.6714, 19.27)),
    (6.129, 0.3, None),
    (4.306, 0.86, (1.5445, 55.96)),  # 5
    (-2.901, 0.5, None),  # 6: stop
    (-4.269, 0.388, (1.5445, 55.96)),
    (2.842, 1.255, None),
    (33.107, 0.481, (1.6714, 19.27)),
    (-20.856, 2.787, None),  # 10
    (-8.636, 0.6, (1.6714, 19.27)),
    (-5.869, 0.397, None),
    (-2.388, 0.432, (1.5445, 55.96)),
    (-3.516, 0.5, None),
    (0.0, 0.105, (1.5168, 64.2)),  # 15
    (0.0, 0.195, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.9112e-03, -1.5546e-05, 6.7772e-04, -6.139e-05),
    2: (0.0, 1.8475e-03, 7.8046e-04, 7.4538e-04, -1.435e-04),
    3: (0.0, -2.4046e-03, -1.4414e-03, -5.4986e-04, -4.4954e-04),
    4: (0.0, -3.2006e-03, -3.1773e-03, -7.586e-04, 1.7843e-04),
    5: (0.0, -1.2499e-02, -2.9279e-03, -8.2432e-04, 5.1155e-04),
    6: (0.0, -2.6964e-04, -7.1603e-04, -1.2165e-03, 3.9514e-04),
    7: (0.0, 1.4553e-01, -1.0374e-01, 5.0677e-02, -1.1549e-02),
    8: (0.0, 1.6999e-01, -7.8555e-02, 3.6428e-02, -3.2533e-03),
    9: (0.0, -3.231e-02, 7.0395e-03, -3.1606e-03, 9.0266e-04),
    10: (0.0, -4.4445e-02, 4.4951e-03, -2.439e-03, 1.8147e-04),
    11: (0.0, -2.7469e-02, -6.6085e-03, 2.3747e-04, 3.3901e-04),
    12: (0.0, -2.1601e-02, -6.6923e-04, 5.7099e-04, -1.0567e-05),
    13: (0.0, 3.557e-02, 6.543e-03, -7.4509e-04, -6.9896e-05),
    14: (0.0, 2.5797e-02, -3.5508e-03, 2.0065e-03, -3.3999e-04),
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

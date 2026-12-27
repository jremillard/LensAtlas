"""US8786961B2/example-7: miniature camera lens, 6 elements, 5.21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.23, None),  # 1: stop
    (2.797, 0.79, (1.5447, 56.2)),
    (-36.787, 0.08, None),
    (2.659, 0.3, (1.632, 23.4)),
    (1.72, 0.62, None),  # 5
    (9.377, 0.28, (1.632, 23.4)),
    (5.646, 0.27, None),
    (8.112, 0.84, (1.5447, 56.2)),
    (4.384, 0.17, None),
    (13.225, 0.92, (1.5447, 56.2)),  # 10
    (-1.112, 0.1, None),
    (3.666, 0.43, (1.5447, 56.2)),
    (0.896, 0.9, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 1.007936, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.32031, 2.1931e-03, -8.5024e-04, -1.5149e-03, 1.2539e-03, -6.237e-04, 0.0, 0.0),
    3: (-15.712, -1.4633e-02, 1.9738e-02, -1.7361e-02, 5.4856e-03, -8.7755e-04, 0.0, 0.0),
    4: (-10.083, -1.8935e-02, 1.3987e-02, -1.1393e-02, 2.2299e-03, 7.7526e-05, 0.0, 0.0),
    5: (-4.1479, 5.2794e-03, 1.3267e-03, -2.6069e-03, 1.1362e-04, 3.7123e-05, 0.0, 0.0),
    6: (-19.597, -3.0462e-02, -3.1842e-03, -7.8711e-04, 1.3449e-03, -7.6426e-05, 0.0, 0.0),
    7: (-17.362, -2.6732e-02, -4.1118e-03, 1.8139e-03, -1.7611e-04, 2.9369e-04, 0.0, 0.0),
    8: (-30.0, -2.6324e-02, 5.1254e-03, -2.0517e-04, 1.0001e-04, -1.7123e-05, 0.0, 0.0),
    9: (-21.621, -1.9178e-02, -1.8855e-03, -7.0819e-04, 1.1499e-05, 2.0357e-05, 0.0, 0.0),
    10: (30.0, -4.5519e-03, -3.6707e-03, -3.4115e-04, 8.099e-06, 9.841e-06, 0.0, 0.0),
    11: (-5.5296, -2.8693e-02, 1.1687e-02, -2.1557e-03, 4.846e-04, -5.2305e-05, -1.5443e-06, 3.7189e-07),
    12: (-10.487, -5.6451e-02, 8.1336e-03, -4.872e-04, 2.7141e-06, 5.0363e-06, -4.3964e-07, 0.0),
    13: (-5.068, -3.7386e-02, 5.9974e-03, -7.292e-04, 4.5597e-05, -1.2092e-06, 1.0773e-08, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

"""US9069154B2/example-2: wide-angle lens, 11 elements, 1 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.14693, 0.64968, (1.491, 57.58)),  # 1
    (4.50858, 2.50127, None),
    (10.76946, 0.36093, (1.70154, 41.24)),
    (2.46601, 1.29356, None),
    (-42.47067, 0.28875, (1.71299, 53.87)),  # 5
    (2.39229, 1.1489, None),
    (-28.0829, 0.21806, (1.618, 63.33)),
    (4.01728, 1.03428, (1.62004, 36.26)),
    (-7.01761, 0.5538, None),
    (2.7523, 1.08798, (1.51742, 52.43)),  # 10
    (-11.14242, 1.59509, None),
    (0.0, -0.01205, None),  # 12: stop
    (-2.80604, 0.17325, (1.83481, 42.73)),
    (11.16702, 0.01444, None),
    (2.36575, 0.76438, (1.58313, 59.38)),  # 15
    (-4.08444, 0.06818, None),
    (5.55392, 0.78877, (1.497, 81.54)),
    (-2.08348, 0.01445, None),
    (-4.56227, 0.17325, (1.834, 37.16)),
    (2.35027, 0.89746, (1.497, 81.54)),  # 20
    (-2.5022, 2.67669, None),
    (0.0, 0.15159, (1.51633, 64.14)),
    (0.0, 0.16021, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1.0, 2.7394133e-02, -5.2227148e-03, 6.8699058e-05, 1.0524034e-04, 5.8828712e-06, -2.4424967e-06, -8.8468824e-08, 4.2075402e-08, -5.4014777e-09, 2.776456e-09, 3.8625505e-09, -2.4956801e-09, 5.022397e-10, -3.6089758e-11, -2.2318116e-14, 5.8668226e-14, 2.3259212e-14, -3.8101803e-15),
    2: (-1.0, 3.311855e-02, -5.2635053e-03, -7.6433672e-04, 4.9156881e-05, 6.7869872e-05, -1.804228e-06, 7.8568031e-08, -2.7139906e-07, -9.9755864e-08, -1.514339e-08, 4.6341517e-09, 1.7538277e-09, -1.2617058e-09, 1.8806857e-10, 7.517931e-12, 2.1559611e-12, 7.1352019e-14, -1.5558458e-13),
    15: (-3.6825179, 4.5684585e-03, 2.7740776e-02, 1.9671707e-02, 4.7429657e-03, 1.1956495e-03, 4.4382448e-03, -1.94446e-03, -1.5061066e-02, 1.1584369e-02, -6.7056176e-03, 8.3783926e-04, 1.7796847e-03, 3.1420314e-02, -2.8407592e-02, -1.163775e-03, -9.6766879e-04, 1.3651322e-03, 1.3531295e-03),
    16: (-12.644172, 3.776722e-04, 5.8118488e-02, -2.7708325e-02, 2.7770219e-02, 5.2798164e-02, 1.2063789e-02, -3.7810755e-02, -3.9427951e-02, -1.4178315e-03, 4.1981393e-02, 2.8874266e-02, -6.6166708e-03, -2.2411255e-02, 3.8658176e-03, -5.468871e-03, -3.1481004e-03, 6.5893949e-04, 2.7648565e-03),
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

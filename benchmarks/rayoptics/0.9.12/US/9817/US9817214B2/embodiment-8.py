"""US9817214B2/embodiment-8: miniature camera lens, 6 elements, 4.42 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.42 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (2.227, 0.538, (1.544, 56)),
    (-200.454, 0.065, None),
    (46.421, 0.491, (1.544, 56)),
    (-6.219, 0.05, None),  # 5
    (7.623, 0.25, (1.642, 22)),
    (2.349, 0.375, None),
    (-14.924, 0.515, (1.64, 23)),
    (-5.309, 0.505, None),
    (-7.089, 0.485, (1.642, 22)),  # 10
    (29.279, 0.13, None),
    (1.681, 0.766, (1.535, 56)),
    (1.504, 0.341, None),
    (0.0, 0.11, (1.514, 55)),
    (0.0, 0.709, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.254, -2.133e-02, 5.2094e-03, -8.5996e-02, 1.2636e-01, -1.2519e-01, 7.412e-02, -1.8002e-02),
    3: (-200.0, -1.0221e-01, 4.4392e-02, -8.1382e-02, 2.748e-01, -3.729e-01, 2.4252e-01, -6.4494e-02),
    4: (-640.21, -7.9436e-02, 9.9051e-02, -1.4981e-01, 4.3731e-01, -6.1408e-01, 4.13e-01, -1.1269e-01),
    5: (-109.59, -1.0933e-01, 4.0076e-01, -9.5377e-01, 1.347e+00, -1.2268e+00, 6.7841e-01, -1.7106e-01),
    6: (47.468, -1.527e-01, 4.9832e-01, -1.1004e+00, 1.5526e+00, -1.4556e+00, 8.5739e-01, -2.3382e-01),
    7: (-14.645, 1.2399e-02, 9.1336e-02, -9.203e-02, 2.4829e-02, 5.9911e-02, -6.1988e-02, 2.5828e-02),
    8: (80.277, -6.2579e-02, -3.1877e-02, 1.4355e-01, -2.1342e-01, 1.5979e-01, -4.1055e-02, -1.0025e-02),
    9: (13.313, -3.6279e-02, -4.8148e-02, 1.1772e-01, -1.2016e-01, 8.3126e-02, -3.1745e-02, 4.6679e-03),
    10: (-171.2, 1.0638e-02, -1.0189e-01, 6.1091e-02, -2.1235e-02, 4.8826e-03, -6.0568e-04, -5.1895e-05),
    11: (178.99, -1.7029e-02, -1.6637e-02, 2.1872e-03, 2.334e-03, -1.0591e-03, 1.9164e-04, -1.4024e-05),
    12: (-5.0155, -1.3326e-01, 6.7947e-02, -2.8414e-02, 7.7664e-03, -1.2016e-03, 9.6381e-05, -3.1326e-06),
    13: (-4.2973, -7.056e-02, 2.7386e-02, -8.3281e-03, 1.6769e-03, -2.1669e-04, 1.5988e-05, -4.9639e-07),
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

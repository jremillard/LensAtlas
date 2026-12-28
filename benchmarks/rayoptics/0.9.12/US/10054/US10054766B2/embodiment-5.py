"""US10054766B2/embodiment-5: miniature camera lens, 6 elements, 3.926 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.926 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.579, 0.32, (1.544, 56)),  # 1: stop
    (1.763, 0.1, None),
    (1.446, 0.804, (1.544, 56)),
    (-7.248, 0.033, None),
    (-29.623, 0.26, (1.65, 21.5)),  # 5
    (4.757, 0.307, None),
    (-20.218, 0.443, (1.65, 21.5)),
    (-25.215, 0.371, None),
    (20.893, 0.695, (1.535, 56)),
    (4.538, 0.03, None),  # 10
    (1.606, 1.019, (1.535, 56)),
    (1.806, 0.381, None),
    (0.0, 0.11, (1.517, 64.1)),
    (0.0, 0.467, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.31563, -2.089e-02, 1.547e-02, -5.812e-02, 1.1772e-01, -1.222e-01),
    2: (-1.45082, -7.989e-02, 5.09e-02, -8.755e-02, 2.5641e-01, -3.3757e-01),
    3: (-0.23638, -8.06e-02, 4.899e-02, -1.5154e-01, 4.1036e-01, -5.594e-01),
    4: (0.0, -1.2561e-01, 4.041e-01, -8.9832e-01, 1.26061e+00, -1.13276e+00),
    5: (98.90508, -1.2241e-01, 4.9016e-01, -1.03004e+00, 1.43688e+00, -1.33699e+00),
    6: (-53.34272, 3.605e-02, 9.117e-02, -9.409e-02, 1.524e-02, 6.115e-02),
    7: (0.0, -5.975e-02, 1.4e-03, 1.2512e-01, -1.7627e-01, 1.2275e-01),
    8: (0.0, -4.025e-02, -3.872e-02, 1.1299e-01, -1.0853e-01, 7.053e-02),
    9: (0.0, 8.709e-02, -1.2183e-01, 5.048e-02, 1.179e-02, -2.596e-02),
    10: (0.0, 4.94e-02, -2.902e-02, 3e-03, 2.04e-03, -9.8e-04),
    11: (-3.03278, -1.1638e-01, 6.232e-02, -2.684e-02, 7.24e-03, -1.1e-03),
    12: (-3.05317, -6.597e-02, 2.369e-02, -7.57e-03, 1.57e-03, -2e-04),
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

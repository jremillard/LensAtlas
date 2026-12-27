"""US9285568B2/example-11: miniature camera lens, 6 elements, 3.907 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.907 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.925, 0.599, (1.5346, 56.27)),  # 1: stop
    (2.911, 0.04, None),
    (3.389, 0.764, (1.5346, 56.27)),
    (-2.452, 0.04, None),
    (-91.137, 0.2, (1.6504, 21.54)),  # 5
    (2.519, 0.344, None),
    (-2.218, 0.296, (1.6504, 21.54)),
    (-4.606, 0.04, None),
    (1.931, 0.42, (1.6097, 26.6)),
    (11.032, 1.067, None),  # 10
    (-2.2, 0.4, (1.5346, 56.27)),
    (-74.479, 0.05, None),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.359, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    1: (-3.77614, 0.0, 3.01755e-02, 0.0, -3.36823e-02, 0.0, 1.70906e-03, 0.0, -1.12853e-02, 0.0, 0.0, 0.0, 0.0),
    2: (-23.3612, 0.0, -1.71453e-03, 0.0, -8.14691e-02, 0.0, 3.62841e-02, 0.0, -1.35998e-02, 0.0, 0.0, 0.0, 0.0),
    3: (-30.0, -4.57098e-03, 4.17225e-02, -6.04947e-03, -1.65795e-02, 4.50865e-03, 3.7465e-02, 2.26813e-03, -1.40809e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-18.2083, 2.09104e-03, -1.28869e-02, 1.16741e-03, 4.14478e-02, 6.70008e-03, 3.10791e-03, 3.65189e-03, -2.28249e-02, 5.41211e-04, 8.97637e-03, 0.0, 0.0),
    5: (-18.1619, -1.36615e-02, -9.86883e-02, 6.44017e-03, -7.13709e-03, 3.71748e-03, 3.36493e-02, 7.62774e-04, -1.1939e-02, 4.09258e-04, 5.75458e-03, 0.0, 0.0),
    6: (-17.8771, -1.72773e-02, -6.86493e-03, -2.35859e-02, -4.58769e-02, 2.01396e-03, 4.23227e-02, 1.85366e-03, -6.43968e-03, -1.30871e-03, 1.10669e-02, 0.0, 0.0),
    7: (-28.8575, 4.17557e-02, 1.31793e-02, 1.03953e-03, -1.52602e-02, -4.7219e-03, -2.75268e-02, 8.70095e-05, 4.10931e-02, 9.04508e-04, -1.25411e-02, 0.0, 0.0),
    8: (1.07199, 2.3271e-02, -2.2772e-02, 2.46439e-04, 3.90285e-02, 9.86406e-05, 7.75095e-03, -5.00346e-05, 8.88531e-04, -2.65424e-04, -2.59183e-03, 0.0, 0.0),
    9: (-17.6687, -1.30489e-02, -3.05297e-02, -2.15977e-04, 2.39831e-02, 7.88861e-04, -9.55415e-03, 1.2453e-04, 2.20751e-03, 5.7615e-06, -5.54352e-04, 0.0, 0.0),
    10: (26.7912, -1.14133e-02, -1.2562e-02, 3.81699e-03, -5.29736e-03, 3.68846e-04, 6.72444e-03, -3.35701e-04, -2.38711e-03, 1.1872e-05, 1.80304e-04, 0.0, 0.0),
    11: (-13.5278, 2.21201e-02, -1.85422e-01, 1.44558e-02, 3.97132e-02, -3.3292e-03, 2.20142e-03, 4.05164e-04, -3.04767e-03, 2.4645e-04, 5.27745e-04, -4.49761e-05, -2.40781e-05),
    12: (30.0, 1.14526e-01, -1.20023e-01, -3.47697e-03, 2.44348e-02, 1.71985e-03, -5.6004e-03, -3.63782e-04, 9.50001e-04, -3.45738e-05, -7.11457e-05, 1.21889e-05, -2.94096e-06),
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

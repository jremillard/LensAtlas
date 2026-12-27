"""US9146380B2/example-5: miniature camera lens, 7 elements, 8.06 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.06 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.519, 1.23, (1.5346, 56.1)),  # 1
    (-43.736, -0.036, None),
    (0.0, 0.125, None),  # 3: stop
    (47.676, 0.299, (1.6355, 24)),
    (5.327, 0.019, None),  # 5
    (7.83, 0.527, (1.5346, 56.1)),
    (-42.991, 0.915, None),
    (-3.638, 0.513, (1.6355, 24)),
    (-3.324, 0.045, None),
    (-181.88, 0.746, (1.6355, 24)),  # 10
    (12.169, 0.424, None),
    (6.735, 1.213, (1.5346, 56.1)),
    (5.708, 0.417, None),
    (7.712, 1.582, (1.5346, 56.1)),
    (4.566, 0.44, None),  # 15
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.927, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.738e-03, -3.235e-04, -2.525e-04, -4.247e-06, 1.297e-07, 3.837e-07, 1.477e-09),
    2: (0.0, 1.218e-02, -1.414e-02, 5.175e-03, -9.562e-04, 8.101e-05, -1.787e-06, -2.744e-07),
    4: (0.0, 1.407e-02, -1.966e-02, 7.903e-03, -1.3e-03, 6.905e-05, -2.305e-06, -5.934e-07),
    5: (0.0, 6.942e-03, -1.262e-02, 3.669e-03, -2.792e-04, -3.558e-05, -1.217e-05, 1.452e-06),
    6: (0.0, 1.235e-02, -2.659e-03, 1.161e-03, -4.378e-05, -1.366e-05, -1.731e-06, -1.449e-06),
    7: (0.0, -1.528e-03, 2.305e-03, 8.006e-04, -4.974e-04, 6.687e-05, 5.972e-06, -5.146e-06),
    8: (0.0, -1.613e-02, 1.695e-03, 3.172e-05, -2.193e-04, -4.379e-06, 9.229e-07, 1.197e-06),
    9: (0.0, -8.3e-03, 1.732e-03, 1.033e-04, 1.298e-05, -2.649e-05, 1.111e-07, 2.724e-06),
    10: (0.0, -7.175e-03, -1.061e-03, -7.978e-05, 1.302e-06, 1.01e-07, 8.469e-07, -3.287e-07),
    11: (0.0, -9.529e-03, -7.676e-04, 1.123e-04, 1.626e-06, 1.332e-07, -4.887e-08, -1.353e-09),
    12: (0.0, -1.194e-02, -3.519e-04, -7.16e-06, 1.572e-06, 4.095e-07, 2.596e-08, -4.119e-09),
    13: (0.0, -1.04e-02, 4.246e-05, 3.007e-06, -4.262e-07, 1.925e-08, 1.185e-09, -1.213e-10),
    14: (0.0, -1.973e-02, 1.274e-03, -2.276e-05, -2.64e-07, 1.481e-10, 5.884e-11, 1.155e-11),
    15: (-6.301, -8.669e-03, 4.496e-04, -1.287e-05, 1.473e-07, 1.087e-08, -5.094e-10, 6.416e-12),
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

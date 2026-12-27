"""US8411374B2/example-1: miniature camera lens, 5 elements, 4.83 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.35, None),  # 1: stop
    (2.44, 0.77, (1.53368, 55.9)),
    (-10.477, 0.13, None),
    (7.505, 0.32, (1.6142, 25.59)),
    (2.024, 0.48, None),  # 5
    (23.914, 0.83, (1.53368, 55.9)),
    (-5.586, 0.58, None),
    (-2.723, 0.64, (1.53368, 55.9)),
    (-1.196, 0.6, None),
    (-7.646, 0.44, (1.53368, 55.9)),  # 10
    (1.971, 0.58, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.599, 1.12317e-02, 3.48314e-03, 2.02768e-03, 0.0, 0.0),
    3: (-576.615, 1.24154e-02, 1.88361e-02, -1.31275e-02, 0.0, 0.0),
    4: (-10.712, -1.53575e-02, 2.10836e-03, -7.90012e-03, -4.54582e-03, 0.0),
    5: (0.131, -7.54593e-02, 4.52138e-02, -2.84244e-02, 5.5979e-03, 0.0),
    6: (0.0, -2.24096e-02, -5.07084e-03, 6.52322e-03, -1.63989e-03, 0.0),
    7: (0.0, -3.24487e-02, 1.44236e-02, -1.10883e-02, 1.77374e-03, 0.0),
    8: (0.919, -3.67292e-02, 4.38769e-02, -1.35498e-02, 1.92171e-03, 2.23362e-05),
    9: (-1.23, 3.10799e-02, -1.28481e-02, 5.50506e-03, -1.42205e-04, -7.64155e-05),
    10: (7.565, 6.14383e-03, -9.94886e-03, 1.37642e-03, 1.88012e-05, -5.36749e-06),
    11: (-8.218, -2.32099e-02, 2.66597e-03, -5.6733e-04, 6.24114e-05, -2.69932e-06),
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

"""US8730594B2/table-5: miniature camera lens, 4 elements, 3.254 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.254 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.390283, 0.6, (1.534622, 56.1603)),  # 1: stop
    (-3.361771, 0.05, None),
    (-3.406991, 0.3, (1.61422, 25.5765)),
    (4.860116, 0.571, None),
    (-2.042695, 0.604, (1.544135, 55.9763)),  # 5
    (-0.741764, 0.097, None),
    (-66.6666, 0.4, (1.534622, 56.1603)),
    (0.930527, 0.3, None),
    (0.0, 0.3, (1.516798, 64.1983)),
    (0.0, 0.6928044, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.1934e-02, -1.7794e-02, -2.07293e-01, 7.361262e-01, -1.940794e+00, 1.8001707e+00, 0.0),
    2: (0.0, 2.33877e-01, -7.53654e-01, 1.487462e-01, 6.166109e-01, 8.83973e-02, -7.58143e-01, 0.0),
    3: (0.0, 4.017497e-01, -9.9147e-01, 7.11202e-02, 3.7375529e+00, -8.711756e+00, 1.1057563e+01, -5.775434e+00),
    4: (0.0, 2.310361e-01, -1.14023e-01, -1.259055e+00, 5.0729995e+00, -7.881817e+00, 4.9578771e+00, 0.0),
    5: (0.0, -3.139e-03, -6.9247e-02, -2.29727e-01, 5.004715e-01, 5.455783e-01, -2.420227e+00, 1.7866983e+00),
    6: (-0.600242, 6.993895e-01, -1.18383e+00, 1.7198708e+00, -1.264343e+00, 4.41837e-01, 0.0, 0.0),
    7: (0.0, -1.54228e-01, -7.8433e-02, 2.502051e-01, -2.11705e-01, 8.01314e-02, -1.1232e-02, 0.0),
    8: (-7.420764, -2.15513e-01, 2.163473e-01, -2.03441e-01, 1.300665e-01, -5.224e-02, 1.15871e-02, -1.089e-03),
    10: (-0.753654, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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

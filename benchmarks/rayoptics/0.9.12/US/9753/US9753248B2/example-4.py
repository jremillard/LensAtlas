"""US9753248B2/example-4: camera lens, 5 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.5361, 0.8, (1.58913, 61.1)),  # 1
    (3.0126, 2.3572, None),
    (9.1283, 4.0808, (1.83481, 42.7)),
    (-6.1636, -0.1, None),
    (0.0, 1.9999, None),  # 5: stop
    (-2.6514, 0.75, (1.6336, 23.6)),
    (5.1283, 0.1784, None),
    (5.3979, 1.7838, (1.53156, 55.1)),
    (-4.6349, 0.2318, None),
    (3.7251, 1.7801, (1.53156, 55.1)),  # 10
    (0.0, 4.0, None),
    (0.0, 1.1, (1.5168, 64.2)),
    (0.0, 0.2337, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -6.5022436e-03, 6.3818055e-03, 6.6318434e-05, -9.751011e-04, -1.7932219e-04, 1.5515118e-04, 9.0128328e-05, -9.6231362e-06),
    7: (-1.0, -1.8445212e-02, -1.2994037e-03, 1.4739498e-03, -3.1479998e-04, 2.3480128e-04, -8.593792e-05, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.1453761e-02, 4.6859253e-03, -2.9894152e-04, -1.8202339e-04, -9.1866666e-05, 1.3354356e-05, 5.2791328e-05, -1.0806298e-05),
    9: (-0.09133631, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -8.625097e-04, -6.2051465e-03, 1.3831654e-03, 2.4954122e-04, -1.8479728e-04, 2.3390572e-05, 0.0, 0.0),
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

"""US11092776B2/example-2: miniature camera lens, 5 elements, 0.87 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.87 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (14.0329, 1.0, (1.743, 49.22)),
    (3.4793, 2.146, None),
    (18.1956, 0.8037, (1.544, 55.86)),
    (1.8, 1.4041, None),  # 5
    (-9.149, 0.9987, (1.661, 20.37)),
    (-3.37, 1.3063, None),
    (0.0, 0.8339, None),  # 8: stop
    (3.0577, 1.4887, (1.697, 55.46)),
    (-0.9678, 0.05, None),  # 10
    (-0.7909, 0.4, (1.661, 20.37)),
    (-1.7736, 0.3491, None),
    (0.0, 0.61, (1.517, 64.17)),
    (0.0, 1.268, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.794071e-02, -1.239915e-02, 1.121893e-03, -3.727015e-05, 0.0),
    5: (-6.400111, 1.936259e-01, -5.540075e-02, 4.173892e-03, 0.0, 0.0),
    6: (0.0, 2.651053e-02, -1.975522e-04, -6.71517e-04, 0.0, 0.0),
    7: (0.0, 3.293261e-02, -7.244497e-03, 1.389994e-03, 0.0, 0.0),
    9: (0.0, 5.650915e-03, -3.347736e-02, 1.671009e-02, -8.54331e-03, 0.0),
    10: (-0.7616447, 1.282899e-01, 4.6675e-04, -1.137488e-02, 3.729226e-03, -4.077999e-04),
    11: (-0.9426743, 2.620588e-01, -7.448148e-02, 2.384125e-02, -4.13521e-03, 0.0),
    12: (0.0, 1.657169e-01, -4.543016e-02, 3.37563e-02, -1.219801e-02, 1.537473e-03),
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

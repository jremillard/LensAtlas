"""US8614856B2/embodiment-3: miniature camera lens, 4 elements, 5.373 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.373 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.754, 0.618, (1.5247, 56.2)),  # 1: stop
    (-4.308, 0.007, None),
    (-34.167, 0.314, (1.585, 30)),
    (2.193, 1.217, None),
    (-1.454, 0.586, (1.5441, 56)),  # 5
    (-0.82, 0.041, None),
    (-84.39, 0.508, (1.5247, 56.2)),
    (1.462, 0.5, None),
    (0.0, 0.25, (1.5168, 64.2)),
    (0.0, 1.824, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.019, -2.624e-02, -1.991e-02, -5.342e-02, 4.102e-02, -6.604e-02, 0.0, 0.0),
    2: (0.284, 2.232e-02, -7.083e-02, -8.579e-02, 1.2518e-01, -6.833e-02, 0.0, 0.0),
    3: (650.474, 5.47e-02, -9.925e-03, -6.939e-02, 1.1556e-01, -3.433e-02, 0.0, 0.0),
    4: (-0.084, 3.682e-02, 4.946e-02, -3.139e-03, -8.425e-03, 4.379e-03, 0.0, 0.0),
    5: (-0.014, 1.472e-03, -8.03e-02, 1.5297e-01, -9.551e-03, -1.929e-02, 0.0, 0.0),
    6: (-3.466, -2.1429e-01, 1.3081e-01, -7.358e-02, 5.15e-02, -9.681e-04, -5.151e-03, 0.0),
    7: (2760.668, -7.052e-02, -8.678e-03, 4.689e-02, -3.486e-02, 1.055e-02, -1.137e-03, 0.0),
    8: (-14.674, -1.1115e-01, 5.72e-02, -2.901e-02, 1.081e-02, -2.899e-03, 4.637e-04, -3.328e-05),
    10: (0.0547, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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

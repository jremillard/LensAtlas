"""USRE46034E/example-2: miniature camera lens, 5 elements, 3.899 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.899 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.604, 0.55, (1.5247, 56.2)),
    (-8.437, 0.15, None),
    (-3.456, 0.3, (1.6142, 26)),
    (-18.051, 0.28, None),  # 5
    (-1.948, 0.28, (1.585, 29)),
    (-4.589, 0.3, None),
    (3.916, 0.8, (1.5247, 56.2)),
    (-1.597, 0.25, None),
    (-2.618, 0.33, (1.5247, 56.2)),  # 10
    (3.256, 0.3, None),
    (0.0, 0.15, (1.51633, 64.12)),
    (0.0, 1.0397, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1439472, 2.032875e-02, -1.399217e-02, 0.0, 0.0),
    3: (1.913498, 4.854973e-03, -1.585207e-02, 0.0, 0.0),
    5: (252.1344, -2.59141e-02, 3.798179e-03, 0.0, 0.0),
    6: (-3.165513, -7.669636e-03, -4.014852e-02, 5.980691e-03, 3.235352e-02),
    7: (-3.8038, 1.097028e-03, 1.770991e-02, 1.736123e-02, 1.453023e-02),
    8: (-56.18736, -3.829839e-02, -1.530875e-02, -3.059261e-03, 4.242948e-04),
    9: (0.08069668, 1.050962e-01, -4.000834e-02, 1.262215e-02, -9.911318e-05),
    10: (2.019736, 4.417573e-02, -3.888932e-02, 1.333875e-02, -4.117009e-03),
    11: (0.8429077, -9.283294e-02, 9.981823e-03, -1.869262e-03, -4.558872e-04),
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

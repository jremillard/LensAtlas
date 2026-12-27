"""US9134509B2/example-3: miniature camera lens, 4 elements, 4.27 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.27 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.841, 0.283, (1.5351, 56.1)),  # 1
    (-2.275, 0.03, None),
    (1.612, 0.731, (1.5351, 56.1)),  # 3: stop
    (12.456, 0.744, None),
    (-0.595, 0.279, (1.6142, 26)),  # 5
    (-0.896, 0.049, None),
    (2.834, 0.717, (1.5351, 56.1)),
    (-42.258, 0.2, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 2.5, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.028, -1.368e-02, 2.243e-04, 1.364e-03, -3.756e-04, 0.0, 0.0, 0.0),
    2: (0.0, 5.574e-02, -1.664e-02, 6.089e-03, -1.039e-03, 0.0, 0.0, 0.0),
    3: (-3.517, 4.452e-02, 1.212e-02, -9.505e-04, -3.473e-02, 0.0, 0.0, 0.0),
    4: (0.0, -6.907e-02, -7.243e-02, 7.723e-02, -5.968e-02, 0.0, 0.0, 0.0),
    5: (-2.449, -4.983e-01, 6.631e-01, 6.554e-01, -1.613e+00, 4.92e-01, 6.196e-01, -3.522e-01),
    6: (-0.7641, 6.518e-02, 2.913e-01, 1.664e-01, -3.389e-01, 1.112e-01, 3.184e-02, -1.815e-02),
    7: (-72.28, 1.382e-02, 6.767e-03, -6.192e-03, 1.814e-03, 7.064e-05, -1.193e-04, 1.486e-05),
    8: (0.0, -3.591e-02, 2.46e-02, -8.341e-03, 7.94e-04, 2.388e-04, -4.123e-05, -6.893e-07),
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

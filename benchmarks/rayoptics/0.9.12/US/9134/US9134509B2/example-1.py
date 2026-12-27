"""US9134509B2/example-1: miniature camera lens, 4 elements, 3.73 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.73 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.686, 0.301, (1.5351, 56.1)),  # 1
    (-2.329, 0.179, None),
    (1.511, 0.717, (1.5351, 56.1)),  # 3: stop
    (24.149, 0.742, None),
    (-0.589, 0.283, (1.6142, 26)),  # 5
    (-0.875, 0.05, None),
    (2.881, 0.848, (1.5351, 56.1)),
    (-16.035, 0.2, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 2.064, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.824, -1.247e-02, 1.49e-03, 2.796e-03, -4.135e-04, 0.0, 0.0, 0.0),
    2: (0.0, 5.469e-02, -1.445e-02, 7.287e-03, -3.925e-04, 0.0, 0.0, 0.0),
    3: (-3.275, 4.305e-02, 6.732e-03, -4.926e-03, -3.314e-02, 0.0, 0.0, 0.0),
    4: (0.0, -6.739e-02, -7.396e-02, 7.107e-02, -6.476e-02, 0.0, 0.0, 0.0),
    5: (-2.377, -5.025e-01, 6.576e-01, 6.524e-01, -1.587e+00, 4.704e-01, 6.153e-01, -3.462e-01),
    6: (-0.7686, 6.618e-02, 2.93e-01, 1.672e-01, -3.392e-01, 1.112e-01, 3.17e-02, -1.767e-02),
    7: (-75.04, 1.343e-02, 6.944e-03, -6.147e-03, 1.824e-03, 7.246e-05, -1.192e-04, 1.466e-05),
    8: (0.0, -3.417e-02, 2.525e-02, -8.31e-03, 7.811e-04, 2.376e-04, -4.056e-05, -4.818e-07),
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

"""US8508865B2/table-3: miniature camera lens, 4 elements, 3.723 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.723 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.605, 0.586, (1.544, 56.1)),
    (-6.534, 0.051, None),
    (38.164, 0.329, (1.64, 23.4)),
    (2.366, 0.821, None),  # 5
    (-2.277, 0.568, (1.544, 56.1)),
    (-0.846, 0.085, None),
    (3.636, 0.395, (1.544, 56.1)),
    (0.857, 0.5, None),
    (0.0, 0.3, (1.517, 64.17)),  # 10
    (0.0, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.89033, 1.9453e-03, -2.4431e-03, -3.2967e-02, -1.3737e-02, 0.0),
    3: (-266.36, -4.5824e-02, -1.1583e-01, 1.905e-01, -7.3373e-02, 0.0),
    4: (0.0, 8.5633e-02, -3.1474e-01, 5.0782e-01, -1.7919e-01, 0.0),
    5: (4.6495, 2.5198e-02, -1.403e-01, 1.6078e-01, -4.0582e-02, 0.0),
    6: (-0.9218, 2.1463e-02, -1.2391e-01, 1.1371e-01, -7.6085e-02, 2.0673e-02),
    7: (-4.0477, -1.2639e-01, 3.1258e-02, -3.9581e-03, 1.9245e-02, -5.383e-03),
    8: (0.46006, -2.0905e-01, 6.7416e-02, 5.9291e-03, -8.0997e-03, 1.2411e-03),
    9: (-6.3958, -1.265e-01, 5.1304e-02, -1.6833e-02, 3.4249e-03, -3.4017e-04),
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

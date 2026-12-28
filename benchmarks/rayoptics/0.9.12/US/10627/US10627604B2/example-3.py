"""US10627604B2/example-3: wide-angle lens, 5 elements, 2.5 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.5 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.495, 0.4, (1.5348, 55.7)),  # 1
    (2.015, 1.264, None),
    (3.309, 0.4, (1.5348, 55.7)),
    (2.985, 1.786, None),
    (-3.253, 2.484, (1.5348, 55.7)),  # 5
    (-3.334, 0.845, None),
    (0.0, 0.797, None),  # 7: stop
    (2.988, 1.877, (1.5348, 55.7)),
    (-1.871, 0.101, None),
    (-2.263, 0.296, (1.6503, 21.5)),  # 10
    (-18.074, 0.577, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 3.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.25, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.7692, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.586, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.8066, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 9.108e-03, -1.602e-03, 4.841e-04, -4.204e-05, 0.0, 0.0, 0.0),
    6: (1.334, 1.235e-02, 3.296e-03, -9.036e-04, 1.823e-04, 0.0, 0.0, 0.0),
    8: (0.0, 7.106e-03, 6.463e-03, -6.224e-03, 1.944e-03, -1.614e-04, -6.43e-05, 1.089e-05),
    9: (-5.737, -6.939e-02, 4.816e-02, -2.305e-02, 6.835e-03, -1.092e-03, 5.902e-05, 2.279e-06),
    10: (0.0, -2.728e-02, 4.023e-02, -1.029e-02, -7.924e-04, 1.496e-03, -3.754e-04, 3.206e-05),
    11: (0.0, -3.015e-02, 3.905e-02, -1.265e-02, 2.561e-03, 3.141e-05, -5.638e-05, 8.108e-06),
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

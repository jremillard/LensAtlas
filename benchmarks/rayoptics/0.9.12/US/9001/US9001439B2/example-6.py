"""US9001439B2/example-6: wide-angle lens, 4 elements, 3.29 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.29 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-248.85, 0.893, (1.544, 55.5)),  # 1
    (122.072, 1.5, None),
    (-23.343, 1.0, (1.636, 23.9)),
    (-7.926, 0.097, None),
    (-149.695, 1.0, (1.636, 23.9)),  # 5
    (-7.011, 0.2, None),
    (0.0, 0.8, None),  # 7: stop
    (8.308, 0.998, (1.619, 63.9)),
    (-4.392, 2.445, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -2.576e-04, 1.094e-05, -6.006e-08, -8.51e-10, 0.0),
    2: (0.0, 1.196e-02, -3.436e-04, 1.043e-05, 4.409e-05, 6.831e-10),
    3: (0.0, 1.068e-03, -8.122e-04, 0.0, 0.0, 0.0),
    4: (0.0, 9.022e-03, 9.202e-03, 0.0, 0.0, 0.0),
    5: (0.0, 2.915e-02, 1.31e-02, 0.0, 0.0, 0.0),
    6: (-42.26, -1.975e-03, 1.276e-02, 0.0, 0.0, 0.0),
    8: (0.0, -1.941e-02, 3.219e-03, 0.0, 0.0, 0.0),
    9: (0.0, -3.233e-02, 2.626e-03, 0.0, 0.0, 0.0),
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

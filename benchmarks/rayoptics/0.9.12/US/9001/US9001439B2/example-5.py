"""US9001439B2/example-5: wide-angle lens, 4 elements, 3.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.3 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-248.85, 0.893, (1.544, 55.5)),  # 1
    (115.367, 2.814, None),
    (-16.119, 1.155, (1.636, 23.9)),
    (-8.116, 0.097, None),
    (-63.307, 1.05, (1.636, 23.9)),  # 5
    (-9.562, 0.42, None),
    (0.0, 0.63, None),  # 7: stop
    (7.276, 0.998, (1.544, 55.5)),
    (-3.238, 2.741, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -2.576e-04, 1.094e-05, -6.006e-08, -8.51e-10, 0.0),
    2: (-1.0, 4.09e-03, -6.675e-05, -8.552e-07, 2.301e-06, 6.831e-10),
    3: (-1.0, 1.67e-03, -2.059e-04, 0.0, 0.0, 0.0),
    4: (-1.0, 8.602e-03, 8.25e-03, 0.0, 0.0, 0.0),
    5: (-1.0, 1.921e-02, 1.172e-02, 0.0, 0.0, 0.0),
    6: (-43.26, 1.169e-02, 2.427e-03, 0.0, 0.0, 0.0),
    8: (-1.0, -1.509e-02, 4.174e-03, 0.0, 0.0, 0.0),
    9: (-1.0, -2.029e-02, 3.808e-03, 0.0, 0.0, 0.0),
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

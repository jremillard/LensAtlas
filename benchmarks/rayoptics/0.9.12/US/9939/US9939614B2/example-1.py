"""US9939614B2/example-1: miniature camera lens, 6 elements, 4.89 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.89 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.574, 0.912, (1.5346, 56.1)),  # 1
    (10.826, 0.295, None),  # 2: stop
    (-4.771, 0.473, (1.5346, 56.1)),
    (-1.685, 0.048, None),
    (-1.795, 0.816, (1.6355, 23.9)),  # 5
    (-5.058, 0.331, None),
    (-3.211, 0.357, (1.5346, 56.1)),
    (-4.669, 0.054, None),
    (-12.945, 0.256, (1.5346, 56.1)),
    (2.882, 0.066, None),  # 10
    (3.249, 1.4, (1.6142, 26)),
    (3.662, 0.2, None),
    (0.0, 0.238, (1.5168, 64.2)),
    (0.0, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 9.198e-03, -6.154e-03, -3.882e-03, 2.628e-02, -2.072e-02, 3.65e-03, 2.137e-04),
    2: (0.0, 1.547e-02, -1.957e-02, 1.607e-02, -3.709e-02, 6.649e-03, 3.695e-03, 1.587e-02),
    3: (0.0, -5.861e-02, 1.589e-01, -5.613e-01, 5.298e-01, -5.491e-02, -8.742e-02, -6.561e-02),
    4: (0.0, -7.337e-04, -9.644e-02, 9.046e-02, -6.969e-02, 4.672e-02, -1.785e-03, -5.654e-02),
    5: (0.0, -1.408e-02, -6.729e-02, 1.273e-01, -1.282e-01, -1.172e-02, 1.591e-01, -1.749e-01),
    6: (0.0, 2.366e-03, 2.186e-02, -3.262e-03, 2.157e-02, -7.062e-03, -6.923e-03, 3.009e-03),
    7: (0.0, -1.925e-02, -7.628e-03, 1.018e-02, 7.098e-03, -2.338e-03, -5.498e-04, 7.686e-05),
    8: (0.0, -4.767e-02, 6.429e-03, -2.408e-03, 1.42e-03, 8.694e-04, 1.406e-04, -1.457e-04),
    9: (0.0, -5.522e-02, -1.534e-02, 2.429e-03, 3.614e-03, -1.818e-04, -1.73e-04, 1.29e-05),
    10: (0.0, -8.64e-02, 5.682e-03, 2.436e-03, 4.996e-05, -5.492e-05, -2.328e-05, -2.479e-06),
    11: (0.0, -9.98e-02, 1.842e-02, 5.236e-04, -2.064e-04, -3.175e-05, -9.304e-06, -1.065e-06),
    12: (0.0, -4.166e-02, 2.987e-03, -4.374e-05, 1.386e-05, -1.728e-06, -4.773e-07, 3.362e-08),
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

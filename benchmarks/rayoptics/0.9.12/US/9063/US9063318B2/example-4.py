"""US9063318B2/example-4: miniature camera lens, 7 elements, 4.67 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.67 / 1.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.947, 0.423, (1.5346, 56.16)),  # 1
    (2.195, 0.342, None),
    (0.0, -0.31, None),  # 3: stop
    (2.907, 0.852, (1.5346, 56.16)),
    (-4.062, 0.056, None),  # 5
    (2.986, 0.305, (1.6355, 23.911)),
    (1.21, 0.22, None),
    (10.737, 0.389, (1.5346, 56.16)),
    (-6.667, 0.535, None),
    (-2.463, 0.478, (1.6355, 23.911)),  # 10
    (-2.6, 0.025, None),
    (2.236, 0.382, (1.5438, 55.57)),
    (4.264, 0.58, None),
    (-4.975, 0.3, (1.5438, 55.57)),
    (4.893, 0.06, None),  # 15
    (0.0, 0.3, (1.5168, 64.198)),
    (0.0, 0.703, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.514e-02, -1.267e-02, 2.965e-03, -7.975e-03, 3.739e-03, -5.366e-04, -1.151e-05),
    2: (0.0, -2.981e-02, -1.795e-02, -1.062e-03, 2.531e-04, 1.878e-04, 4.815e-05, -3.502e-05),
    4: (0.0, 1.517e-02, -1.896e-03, 6.378e-03, -3.606e-04, -3.374e-04, 1.398e-05, 5.232e-05),
    5: (0.0, 8.718e-02, -3.512e-02, 4.702e-03, 5.885e-03, -1.9e-03, 6.85e-05, -1.702e-10),
    6: (-31.71, -7.635e-02, 5.147e-03, 8.248e-03, 1.08e-04, -6.483e-04, 7.455e-09, 3.54e-09),
    7: (-5.117, 5.084e-03, -2.68e-02, 1.936e-02, 2.465e-03, -8.552e-03, 4.81e-03, -7.751e-15),
    8: (0.0, 1.333e-01, -2.718e-02, -2.275e-02, 4.214e-03, 7.364e-03, -3.03e-03, 0.0),
    9: (0.0, 1.166e-01, 8.934e-03, -2.356e-02, 6.432e-03, 8.451e-05, -3.635e-04, 0.0),
    10: (0.0, 1.648e-01, -1.034e-01, 4.037e-02, -6.22e-03, -6.714e-04, 2.031e-04, -2.461e-08),
    11: (-1.779, 3.002e-02, -1.928e-02, 1.61e-03, 3.245e-03, -6.733e-04, 7.039e-06, -2.005e-05),
    12: (-7.605, -3.902e-03, -2.818e-02, 5.029e-03, 4.479e-05, -1.233e-05, -2.613e-06, 4.552e-07),
    13: (0.0, 1.529e-02, -4.334e-02, 1.402e-02, -2.336e-03, 1.72e-04, 1.772e-06, -1.893e-08),
    14: (2.911, -5.099e-02, 1.168e-02, 7.135e-04, -6.781e-05, -2.534e-05, 2.218e-07, 3.522e-07),
    15: (-42.08, -4.642e-02, 6.574e-03, -5.918e-04, 5.885e-05, 3.887e-07, -8.69e-07, 1.116e-07),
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

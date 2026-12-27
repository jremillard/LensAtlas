"""US11841486B2/example-15: camera lens, 15 elements, 29.906 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 29.906 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (642.9586, 5.882, (2.00001, 16.89)),  # 1
    (-164.66697, 1.863, None),
    (-99.52183, 2.0, (1.61064, 54.41)),
    (33.83357, 15.951, None),
    (-47.6818, 1.86, (1.70668, 31.21)),  # 5
    (51.06375, 13.761, (1.98542, 25.79)),
    (-87.22549, 0.2, None),
    (126.67025, 12.325, (1.72259, 55.37)),
    (-47.54495, 2.02, (1.97455, 17.92)),
    (-275.2742, 0.1, None),  # 10
    (171.98328, 5.821, (1.43875, 94.66)),
    (-113.39789, 0.01, None),
    (46.43027, 5.041, (1.59522, 67.73)),
    (84.61748, 6.5, None),
    (55.77297, 4.0, (2, 15)),  # 15
    (202.80478, 0.605, None),
    (27.63715, 8.988, (1.58689, 61.66)),
    (-134.09655, 1.55, (1.85789, 22.11)),
    (19.09448, 5.638, None),
    (0.0, 5.927, None),  # 20: stop
    (-28.037, 1.5, (1.89872, 28.11)),
    (-44.46753, 1.25, None),
    (-96.25411, 6.671, (1.74032, 53.97)),
    (-23.20962, 0.5, None),
    (63.33337, 6.0, (1.90048, 37.95)),  # 25
    (-32.84508, 1.31, (1.47999, 58.75)),
    (33.51612, 11.9, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    21: (0.0, -5.0827829e-05, -1.1853379e-07, 9.4795512e-09, -2.7750209e-10, 5.849073e-12, -7.6027021e-14, 5.7225628e-16, -2.2972054e-18, 3.8030548e-21),
    22: (0.0, -2.1426467e-05, -4.7548185e-08, 5.2403072e-09, -1.0968658e-10, 2.027744e-12, -2.5419242e-14, 1.8641103e-16, -7.2476475e-19, 1.1546366e-21),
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

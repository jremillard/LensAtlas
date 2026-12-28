"""US10197779B2/embodiment-3: wide-angle lens, 10 elements, 2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 2 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.195, 1.2, (1.804, 46.6)),  # 1
    (11.653, 5.0, None),
    (14.557, 0.7, (2.001, 29.1)),
    (6.859, 4.19, None),
    (20.501, 0.5, (1.8061, 40.7)),  # 5
    (5.716, 3.99, None),
    (-73.177, 0.45, (1.59522, 67.7)),
    (9.142, 0.86, None),
    (13.936, 0.45, (2.10205, 16.8)),
    (7.462, 10.57, (2.00069, 25.5)),  # 10
    (-13.962, 4.64, None),
    (0.0, 2.56, None),  # 12: stop
    (6.32, 1.94, (1.4971, 81.6)),
    (-17.197, 0.09, None),
    (66.768, 1.39, (1.497, 81.5)),  # 15
    (-5.178, 0.45, (1.84666, 23.8)),
    (16.143, 2.64, None),
    (13.935, 3.54, (1.55332, 71.7)),
    (-5.438, 1.2, None),
    (0.0, 1.5, (1.5163, 64.1)),  # 20
    (0.0, 2.24, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.00114, -1.01987e-04, -5.728e-06, -7.9018e-08, 2.6292e-09),
    6: (-0.0726641, -3.63561e-04, -2.44288e-05, -2.31468e-07, -2.01264e-09),
    13: (-3.5184, 2.29819e-03, 3.0757e-04, -3.86576e-05, 3.46968e-06),
    14: (4.84763, 1.34834e-03, 2.43191e-04, 0.0, 0.0),
    18: (-3.04798, -6.21861e-04, 2.90573e-05, 1.09122e-06, -4.37169e-08),
    19: (-3.38885, -1.03947e-03, 4.88982e-05, 2.37243e-07, 0.0),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))

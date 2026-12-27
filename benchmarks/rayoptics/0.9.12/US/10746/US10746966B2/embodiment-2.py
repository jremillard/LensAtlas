"""US10746966B2/embodiment-2: camera lens, 6 elements, 10.76 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10.76 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.862, 0.877, (1.544, 56)),  # 1: stop
    (5.731, 0.3, None),
    (9.934, 1.486, (1.535, 57.1)),
    (-8.194, 0.109, None),
    (252.117, 0.46, (1.661, 20.4)),  # 5
    (5.433, 0.52, None),
    (-7.429, 0.45, (1.661, 20.4)),
    (-25.284, 0.15, None),
    (-15.87, 1.026, (1.661, 20.4)),
    (-4.402, 1.05, None),  # 10
    (-2.582, 0.501, (1.544, 56)),
    (-6.305, 0.589, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.811, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.032802, -6.0442e-04, -1.622e-04, 7.0563e-07, -1.3988e-06, -1.1821e-06, -2.5451e-07, -2.405e-08),
    2: (0.0, 1.7436e-03, 2.0774e-04, -1.1192e-05, 1.1117e-06, 1.0541e-06, -9.4854e-08, -1.0299e-07),
    3: (0.0, -6.3866e-04, 2.1473e-06, 3.9475e-05, 2.0144e-06, -1.329e-06, -1.2117e-07, 4.9684e-09),
    4: (0.0, 1.2655e-04, -5.2649e-04, -7.7839e-05, 7.745e-06, 4.1673e-07, -1.7105e-06, 7.678e-08),
    5: (0.0, -6.527e-04, 5.7888e-05, -4.2231e-06, -2.3871e-05, -3.3749e-06, 1.0454e-06, 7.642e-08),
    6: (0.98374, 1.1195e-03, -2.1981e-04, 6.1431e-05, 1.1294e-05, -1.2755e-05, -1.2174e-05, -4.9601e-06),
    7: (0.0, -1.0145e-03, -6.1916e-04, -2.1262e-04, -3.234e-05, -7.6586e-06, -1.1951e-05, -1.0336e-05),
    8: (0.0, 1.1878e-03, 5.9856e-04, 2.3246e-04, 3.6456e-05, -6.3357e-06, -3.9896e-06, 9.9518e-07),
    9: (0.0, -1.4383e-03, -2.5474e-04, -8.3632e-05, -1.9274e-05, 3.8029e-07, 2.6025e-06, 9.093e-07),
    10: (-0.94988, 1.5549e-03, -3.3709e-05, -1.7805e-04, -4.5475e-05, -7.1366e-06, -3.3189e-07, 1.5506e-06),
    11: (0.0, 3.5209e-03, -9.9401e-05, -1.0311e-04, -4.343e-05, -2.1247e-05, -4.6754e-06, 3.284e-06),
    12: (0.11909, -4.5733e-03, -1.9416e-04, -6.514e-05, -1.9376e-05, -2.6624e-07, 8.1258e-07, -1.8154e-09),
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

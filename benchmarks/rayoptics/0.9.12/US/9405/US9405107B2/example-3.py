"""US9405107B2/example-3: telephoto lens, 21 elements, 85.06 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 85.06 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (115.2238, 3.2, (1.8061, 40.92)),  # 1
    (78.1021, 15.0, (1.497, 81.54)),
    (-1062.4336, 17.5, None),
    (116.1569, 3.2, (1.80518, 25.42)),
    (83.9701, 11.61, (1.497, 81.54)),  # 5
    (3809.4857, 0.5, None),
    (126.7708, 6.79, (1.497, 81.54)),
    (792.2425, 6.03, None),
    (-198.1716, 2.5, (1.51633, 64.14)),
    (85.0071, 3.94, None),  # 10
    (-734.9383, 6.14, (1.80518, 25.42)),
    (-62.7447, 2.5, (1.6727, 32.1)),
    (4589.378, 2.6, None),
    (534.0935, 2.0, (1.6968, 55.53)),
    (28.4821, 5.01, (1.80518, 25.42)),  # 15
    (63.1974, 4.06, None),
    (-80.3434, 1.7, (1.804, 46.58)),
    (214.331, 56.63, None),
    (173.7754, 4.15, (1.71299, 53.87)),
    (-153.2429, 0.2, None),  # 20
    (55.7735, 5.63, (1.71299, 53.87)),
    (1258.0362, 0.2, None),
    (38.2619, 9.0, (1.497, 81.54)),
    (-191.3425, 1.7, (1.8, 29.84)),
    (42.1811, 6.18, None),  # 25
    (0.0, 13.69, None),  # 26: stop
    (147.2817, 2.62, (1.80518, 25.42)),
    (37.6155, 9.57, None),
    (58.3242, 10.27, (1.84139, 24.56)),
    (-39.0751, 1.09, None),  # 30
    (-36.1296, 1.5, (1.804, 46.58)),
    (1285.3252, 0.2, None),
    (41.7666, 8.24, (1.497, 81.54)),
    (-12319.0027, 1.7, (1.84666, 23.78)),
    (35.7876, 12.26, None),  # 35
    (38.3322, 6.93, (1.48749, 70.23)),
    (-441.1128, 28.5, None),
    (0.0, 2.3, (1.51633, 64.14)),
    (0.0, 5.06, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    9: (-148.83606, -2.3436467e-06, 2.4106442e-08, 2.0839905e-09, 1.949685e-11, -2.6626023e-12, -6.1340985e-14, 4.5217422e-16, 2.0648197e-16, -4.3936729e-18),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

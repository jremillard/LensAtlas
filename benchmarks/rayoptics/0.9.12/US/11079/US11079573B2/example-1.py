"""US11079573B2/example-1: telephoto lens, 26 elements, 271.54 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 271.54 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (430.7013, 7.07, (1.6727, 32.1)),  # 1
    (-727.3321, 0.4562, None),
    (165.972, 10.75, (1.43875, 94.66)),
    (-1120.2835, 20.2132, None),
    (105.9369, 13.91, (1.497, 81.54)),  # 5
    (-218.34, 3.16, (1.83481, 42.74)),
    (775.7212, 1.6106, None),
    (91.4829, 11.02, (1.497, 81.54)),
    (-267.53, 2.72, (1.91082, 35.25)),
    (141.8275, 22.215, None),  # 10
    (266.7587, 4.11, (1.80809, 22.76)),
    (-266.7587, 0.3002, None),
    (266.7635, 2.0, (1.8, 29.84)),
    (47.2925, 9.4871, None),
    (0.0, 18.6296, None),  # 15: stop
    (61.1684, 1.81, (1.54814, 45.78)),
    (39.38, 6.6, (1.6968, 55.53)),
    (0.0, 4.92, None),
    (36.1305, 2.3, (1.60342, 38.03)),
    (23.9164, 7.9, None),  # 20
    (415.3848, 2.28, (1.95906, 17.47)),
    (-91.476, 1.51, (1.734, 51.47)),
    (42.9219, 1.89, None),
    (-217.2372, 1.4, (1.801, 34.97)),
    (66.6268, 3.2077, None),  # 25
    (51.5518, 3.11, (1.90366, 31.31)),
    (0.0, 1.0602, None),
    (-77.9583, 1.4, (1.80809, 22.76)),
    (145.8634, 4.4301, None),
    (133.6002, 4.28, (1.8061, 40.93)),  # 30
    (-60.7409, 0.6043, None),
    (53.252, 8.63, (1.65412, 39.68)),
    (-53.252, 1.9, (1.8, 29.84)),
    (154.3014, 4.29, None),
    (80.6062, 0.93, (1.883, 39.22)),  # 35
    (22.997, 6.03, (1.64769, 33.84)),
    (-42.1232, 3.27, None),
    (-29.231, 0.93, (1.883, 39.22)),
    (29.231, 6.49, (1.72825, 28.32)),
    (-29.231, 0.93, (1.883, 39.22)),  # 40
    (75.0001, 0.1, None),
    (43.0957, 6.63, (1.51633, 64.06)),
    (-34.2796, 1.1, None),
    (-48.659, 1.0, (1.95906, 17.47)),
    (-108.777, 12.5726, None),  # 45
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, -0.00214, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    42: (0.0, -4.0069027e-06, -4.0116511e-06, 1.9322476e-06, -3.0556474e-07, 1.5084145e-08, 5.3417505e-10, -2.9150133e-11, -3.4316109e-12, 2.7309242e-14, 1.0843229e-14, 3.4115327e-16, -4.2858995e-17, 7.6873928e-19),
    43: (0.0, -2.9797401e-05, 5.0678274e-06, -1.4104856e-06, 2.5633878e-07, -2.0298979e-08, -2.9461048e-10, 9.2188992e-11, 3.0094687e-12, -3.1391599e-13, -2.6925527e-14, 3.5621021e-16, 1.7401064e-16, -6.1116557e-18),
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
# From surface 45, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[44:-1])
)
print(json.dumps(out))

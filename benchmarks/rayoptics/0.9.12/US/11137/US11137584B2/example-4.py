"""US11137584B2/example-4: camera lens, 11 elements, 16.31 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 16.31 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.002, 1.0, (1.53996, 59.46)),  # 1
    (16.985, 5.0, None),
    (30.003, 1.24, (1.51633, 64.06)),
    (9.994, 7.32, None),
    (17.447, 1.78, (1.72916, 54.68)),  # 5
    (82.763, 3.77, None),
    (0.0, 2.02, None),  # 7: stop
    (33.666, 2.34, (2.001, 29.13)),
    (-16.184, 0.89, (1.72916, 54.68)),
    (49.244, 1.19, None),  # 10
    (-36.872, 2.2, (1.58313, 59.38)),
    (-11.65, 0.2, None),
    (-11.747, 0.92, (1.85478, 24.8)),
    (18.542, 5.16, (1.59522, 67.73)),
    (-13.493, 1.89, None),  # 15
    (169.998, 3.38, (1.883, 40.76)),
    (-26.271, 3.45, None),
    (-27.339, 2.03, (1.94595, 17.98)),
    (-28.591, 1.54, (1.72047, 34.71)),
    (-228.18, 11.31, None),  # 20
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 1.08, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.7810118e-04, -2.034698e-06, 1.8047583e-08, -6.4340814e-11),
    4: (0.0, 1.8518681e-04, -1.8777566e-06, 1.5799399e-08, -1.1582192e-11),
    11: (0.0, 1.8378468e-05, -1.3460604e-07, 8.9295461e-08, -8.1424137e-10),
    12: (0.0, 1.5305562e-04, -2.4296996e-07, 7.3405038e-08, -3.1757218e-10),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))

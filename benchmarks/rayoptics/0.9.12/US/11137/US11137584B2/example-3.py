"""US11137584B2/example-3: camera lens, 10 elements, 16.48 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 16.48 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.356, 1.0, (1.53996, 59.73)),  # 1
    (17.01, 5.0, None),
    (29.98, 1.25, (1.51633, 64.06)),
    (9.975, 5.7, None),
    (17.372, 1.66, (1.72916, 54.68)),  # 5
    (48.583, 4.86, None),
    (0.0, 2.39, None),  # 7: stop
    (27.246, 2.56, (2.00069, 25.46)),
    (-14.909, 0.64, (1.72047, 34.71)),
    (33.642, 0.83, None),  # 10
    (-25.261, 1.69, (1.58313, 59.38)),
    (-11.86, 0.2, None),
    (-12.204, 0.85, (1.84666, 23.78)),
    (21.022, 4.72, (1.72916, 54.68)),
    (-14.562, 3.34, None),  # 15
    (174.9, 3.16, (1.83481, 42.74)),
    (-35.411, 4.27, None),
    (-22.728, 1.32, (1.85478, 24.8)),
    (-42.023, 11.1, None),
    (0.0, 2.85, (1.51633, 64.14)),  # 20
    (0.0, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.0475055e-04, -2.8858581e-06, 2.6924719e-08, -1.1080869e-10),
    4: (0.0, 2.2955992e-04, -2.8272217e-06, 2.6938117e-08, -1.4157104e-10),
    11: (0.0, 1.9239198e-05, 3.6727167e-07, 1.5572212e-07, -1.0598583e-09),
    12: (0.0, 1.4097228e-04, 5.1002854e-07, 1.3065139e-07, -2.3152786e-10),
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

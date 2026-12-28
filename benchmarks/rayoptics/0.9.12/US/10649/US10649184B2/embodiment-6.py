"""US10649184B2/embodiment-6: wide-angle lens, 8 elements, 2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.507, 1.25, (1.48749, 70.2)),  # 1
    (10.511, 3.06, None),
    (15.428, 1.0, (1.95906, 17.5)),
    (7.299, 5.53, None),
    (-30.857, 1.0, (1.72903, 54)),  # 5
    (3.923, 1.59, None),
    (9.089, 13.77, (2.00069, 25.5)),
    (-30.3, 1.45, None),
    (0.0, 1.1, None),  # 9: stop
    (6.33, 5.69, (1.497, 81.5)),  # 10
    (-6.332, 0.41, None),
    (-4.591, 0.4, (1.85478, 24.8)),
    (37.865, 2.66, (1.497, 81.5)),
    (-6.205, 0.3, None),
    (10.007, 3.12, (1.55332, 71.7)),  # 15
    (-7.135, 1.46, None),
    (0.0, 1.6, (1.5163, 64.1)),
    (0.0, 2.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (3.99706, 0.0, 7.54242e-07, -4.06321e-07, 9.99311e-09),
    6: (-3.19199, 2.82797e-03, -9.139e-05, -4.23232e-07, 7.13283e-08),
    15: (1.04119, -1.28724e-03, 5.41024e-05, -3.15358e-06, 4.81716e-08),
    16: (0.0522651, 1.16275e-03, -1.42289e-05, 0.0, 0.0),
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))

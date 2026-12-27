"""US10107993B2/example-6: miniature camera lens, 5 elements, 0.7 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.7 / 1.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.4, 0.9, (1.883, 40.76)),  # 1
    (4.65, 4.0, None),
    (22.509, 1.53, (1.5255, 55.2)),
    (1.311, 1.73, None),
    (5.104, 2.54, (1.61441, 25.11)),  # 5
    (-4.255, 1.76, None),
    (0.0, 0.14, None),  # 7: stop
    (3.151, 1.69, (1.5255, 55.2)),
    (-0.958, 0.1, None),
    (-1.272, 0.5, (1.61441, 25.11)),  # 10
    (-2.703, 0.4, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.54429, 69.85)),
    (0.0, 0.11, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.17385e-02, -1.84005e-03, 9.22521e-05, -1.60746e-06),
    4: (-0.854, 1.94426e-02, -1.02794e-02, 9.26569e-04, -3.88434e-05),
    5: (0.0, -1.63411e-03, 2.86964e-03, -2.76546e-04, 1.10422e-06),
    6: (0.0, 1.15753e-02, 4.42631e-04, -1.07688e-04, 1.92305e-06),
    8: (0.0, -1.8244e-02, -2.2523e-02, -3.65954e-03, -3.062e-02),
    9: (-0.711, 1.21196e-01, -1.0353e-01, 2.30865e-02, 7.89597e-04),
    10: (0.0, 4.36412e-02, -1.18056e-01, 9.29479e-03, 5.84465e-02),
    11: (0.732, -1.28579e-02, -2.29685e-02, 1.53332e-02, 2.95746e-03),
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

"""US11391925B2/table-5: wide-angle lens, 6 elements, 0.9 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.9 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.319, 1.0, (1.804, 46.5)),  # 1
    (3.105, 1.543, None),
    (4.378, 0.484, (1.536, 56)),
    (0.872, 1.651, None),
    (3.171, 1.301, (1.64, 23.5)),  # 5
    (-41.0, 0.358, None),
    (0.0, 0.09, None),  # 7: stop
    (26.147, 1.278, (1.804, 39.6)),
    (-2.96, 0.181, None),
    (3.357, 0.364, (1.64, 23.5)),  # 10
    (0.678, 0.0, None),
    (0.678, 2.757, (1.536, 56)),
    (-2.164, 0.11, None),
    (0.0, 0.33, (1.517, 64.2)),
    (0.0, 0.364, None),  # 15
    (0.0, 0.44, (1.517, 64.2)),
    (0.0, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-10.7, 8.85e-03, -5.05e-03, 1.28e-03, -1.6e-04, 9.84e-06, -2.69e-07),
    4: (-0.896, 2.26e-02, 2.51e-02, -1.1e-02, 3.66e-03, 4.51e-04, 1.29e-03),
    5: (-4.39, 3.78e-02, 4.87e-03, 1.92e-03, 4.79e-04, -6.8e-04, 5.21e-04),
    6: (0.0, 3.55e-02, 2.06e-02, -5.22e-02, 1.54e-01, -2.24e-01, 1.26e-01),
    10: (0.043, -3.4e-02, 9.06e-03, 1.52e-03, 3.43e-03, -1.16e-03, -4.71e-03),
    11: (-1.25, 2.5e-02, 5.51e-02, -5.04e-05, 2.86e-03, 2.04e-04, -5.22e-03),
    12: (-1.25, 2.5e-02, 5.51e-02, -5.04e-05, 2.86e-03, 2.04e-04, -5.22e-03),
    13: (-6.38, 1.75e-03, 1.13e-03, -2.17e-03, 3.7e-04, -3.77e-06, -3.92e-05),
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

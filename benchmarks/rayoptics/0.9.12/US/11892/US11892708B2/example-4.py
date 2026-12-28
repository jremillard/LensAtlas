"""US11892708B2/example-4: wide-angle lens, 11 elements, 4.89 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 4.89 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.204, 1.75, (2.001, 29.1)),  # 1
    (10.624, 7.72, None),
    (24.232, 0.95, (2.001, 29.1)),
    (12.748, 6.79, None),
    (-12.957, 0.95, (1.854, 40.4)),  # 5
    (278.285, 2.15, None),
    (-48.376, 4.1, (2.001, 29.1)),
    (-14.676, 6.9, None),
    (0.0, 13.0, (1.51633, 64.1)),
    (0.0, 1.5, None),  # 10
    (0.0, 1.5, None),  # 11: stop
    (44.079, 0.7, (1.83481, 42.7)),
    (13.067, 3.8, (1.54072, 47.2)),
    (-17.531, 3.25, None),
    (0.0, 12.0, (1.51633, 64.1)),  # 15
    (0.0, 1.5, None),
    (33.445, 3.77, (1.497, 81.5)),
    (-12.867, 0.85, (1.804, 46.6)),
    (-34.227, 0.0, None),
    (27.869, 4.13, (1.497, 81.5)),  # 20
    (-22.81, 0.3, None),
    (148.722, 0.75, (1.95375, 32.3)),
    (10.283, 6.47, (1.497, 81.5)),
    (-27.769, 13.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.25358e-05, 2.20598e-07, -6.10712e-09, 3.74834e-11, -7.69846e-14),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

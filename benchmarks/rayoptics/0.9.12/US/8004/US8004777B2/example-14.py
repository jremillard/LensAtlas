"""US8004777B2/example-14: miniature camera lens, 4 elements, 4.22 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.22 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.721, 0.716, (1.5305, 55.7)),
    (112.701, 0.05, None),
    (4.093, 0.35, (1.632, 23.4)),
    (1.784, 0.635, None),  # 5
    (-6.829, 0.68, (1.5305, 55.7)),
    (-2.113, 0.912, None),
    (1.966, 0.45, (1.5305, 55.7)),
    (1.029, 0.55, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.358382, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.557287, -3.87529e-03, 2.76089e-03, 9.80518e-03, -6.68125e-03, 0.0),
    3: (-29.9419, 5.99754e-02, 5.19168e-02, -2.02221e-02, 2.52517e-02, 0.0),
    4: (-3.34278, -1.11534e-02, 3.63835e-02, 1.10419e-02, -9.23944e-03, 0.0),
    5: (-1.76835, -1.87127e-03, 8.51496e-03, 2.47023e-02, -5.83535e-03, 0.0),
    6: (23.4611, 5.74265e-03, 6.78494e-03, 1.3395e-02, -1.26263e-02, 3.82786e-03),
    7: (0.116809, 2.10331e-03, 1.44314e-02, 5.71873e-03, 1.12536e-03, -1.03548e-03),
    8: (-23.5706, -1.46672e-01, 4.75667e-02, -6.43218e-03, 3.99116e-04, -9.0111e-06),
    9: (-6.83341, -6.85342e-02, 1.66888e-02, -3.19195e-03, 3.80593e-04, -1.85925e-05),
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

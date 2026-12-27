"""US8004777B2/example-10: miniature camera lens, 4 elements, 3.37 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.37 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.245, 0.67, (1.5305, 55.7)),
    (-2.235, 0.05, None),
    (3.759, 0.3, (1.632, 23.4)),
    (1.363, 0.664, None),  # 5
    (-2.458, 0.632, (1.5305, 55.7)),
    (-0.994, 0.148, None),
    (2.432, 0.429, (1.5305, 55.7)),
    (0.846, 0.6, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.493119, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.04055, -5.08259e-02, -9.12282e-02, 1.78359e-02, -1.35118e-01, 0.0),
    3: (-2.57676, -5.57768e-02, -6.21506e-02, 8.23211e-03, -5.85198e-02, 0.0),
    4: (-2.3271, -4.71611e-02, 7.94509e-02, 6.5953e-03, -1.61603e-03, 0.0),
    5: (-2.85598, 3.15459e-02, 5.35909e-02, -2.1307e-02, 3.00176e-02, 0.0),
    6: (4.54281, 1.59892e-01, -1.3342e-01, 1.08199e-01, -2.72226e-02, 0.0),
    7: (-2.81298, 2.10335e-02, -3.60641e-02, 2.03228e-02, 1.40642e-02, -9.30634e-03),
    8: (-30.0, -1.88138e-01, 9.71991e-02, -2.72593e-02, 5.12675e-03, -4.78194e-04),
    9: (-5.89123, -1.49216e-01, 5.66733e-02, -1.63489e-02, 2.35813e-03, -1.17743e-04),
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

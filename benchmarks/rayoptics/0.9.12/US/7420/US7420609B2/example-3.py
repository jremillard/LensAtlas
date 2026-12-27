"""US7420609B2/example-3: miniature camera lens, 3 elements, 4.41 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.41 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.109, 1.15, (1.5318, 56)),  # 1
    (4.408, 0.27, None),
    (0.0, 0.76, None),  # 3: stop
    (-1.876, 1.35, (1.5318, 56)),
    (-1.008, 0.1, None),  # 5
    (6.557, 0.82, (1.583, 30)),
    (1.644, 0.38, None),
    (0.0, 0.5, (1.583, 30)),
    (0.0, 1.272821, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.99764, -2.398e-03, -1.1126e-03, 7.9193e-04, 4.5128e-04, -5.1195e-04),
    2: (2.2332, -7.2924e-03, 5.6445e-02, -8.5386e-02, 1.3287e-03, 0.0),
    4: (-0.0374, -1.1489e-02, -1.2853e-01, 1.5021e-01, -2.7677e-02, 0.0),
    5: (-2.6284, -1.3746e-01, 5.858e-02, -2.9805e-02, 7.7157e-03, 1.8091e-04),
    6: (-100.0, -5.3243e-02, 2.0895e-02, -2.4899e-03, -1.8375e-04, 3.051e-05),
    7: (-1.0581, -5.7551e-02, 1.2551e-02, -1.317e-03, 1.867e-05, -1.9949e-07),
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

"""US7218461B2/example-8: miniature camera lens, 3 elements, 3.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.86 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.171, 0.93, (1.51633, 64.1)),  # 1
    (2.479, 0.18, None),
    (0.0, 0.5, None),  # 3: stop
    (-0.722, 0.55, (1.5318, 56)),
    (-0.722, 0.35, None),  # 5
    (-5.839, 0.89, (1.583, 30)),
    (15.726, 0.5, None),
    (0.0, 0.09, (1.7415, 14.7)),
    (0.0, 0.634936, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.11297, 1.8353e-02, -3.5559e-04, 9.0423e-03, 1.0582e-01, -1.9049e-01, 1.1853e-01),
    2: (5.2909, -2.8948e-02, 1.5098e-01, -1.0492e+00, 3.36e+00, -3.1224e+00, 0.0),
    4: (0.39847, -1.6068e-01, 7.4006e-01, -7.5813e-01, -2.9168e+00, 2.3551e+00, 0.0),
    5: (-1.6053, -3.0156e-01, 3.207e-03, 1.0585e-04, -3.4257e-02, -3.653e-01, 0.0),
    6: (5.8134, 6.5464e-02, -2.2505e-02, 5.3411e-04, 3.1387e-04, 1.6295e-04, -3.6864e-05),
    7: (50.0, -7.1324e-02, 2.4613e-02, -6.7158e-03, 4.4484e-04, 8.2289e-05, -1.3785e-05),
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

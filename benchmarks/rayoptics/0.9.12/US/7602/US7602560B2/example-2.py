"""US7602560B2/example-2: miniature camera lens, 3 elements, 2.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.82 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.912, 0.57, (1.58913, 61.2)),  # 1: stop
    (1.342, 0.4, None),
    (4.796, 0.5, (1.58913, 61.2)),
    (2.251, 0.25, None),
    (1.548, 0.76, (1.58913, 61.2)),  # 5
    (2.087, 0.28, None),
    (0.0, 0.4, (1.51633, 64.1)),
    (0.0, 0.180249, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.1712, 3.5319e-01, 5.9309e-01, -3.8765e+00, 1.6028e+01, -2.3602e+01),
    2: (1.9031, 1.3795e-01, 1.0257e+00, -8.2172e+00, 4.5139e+01, -6.8786e+01),
    3: (-13.064, -2.1402e-01, 4.2196e-01, -1.1051e+00, 1.2848e+00, -4.0354e-01),
    4: (-30.0, -1.8132e-01, 3.349e-01, -3.9312e-01, 2.3427e-01, -5.7451e-02),
    5: (-9.9406, -1.8351e-01, 5.8356e-02, 2.6167e-02, -2.459e-02, 4.8367e-03),
    6: (-11.267, -9.5574e-02, -7.6973e-03, 6.7328e-03, -2.6532e-04, -3.4709e-04),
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

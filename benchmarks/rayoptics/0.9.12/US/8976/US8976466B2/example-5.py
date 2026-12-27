"""US8976466B2/example-5: miniature camera lens, 5 elements, 3.88 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.88 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.31, None),  # 1: stop
    (1.78, 0.62, (1.53463, 56.22)),
    (-19.519, 0.1, None),
    (9.592, 0.3, (1.61417, 25.64)),
    (1.88, 0.28, None),  # 5
    (3.592, 0.43, (1.53463, 56.22)),
    (10.75, 0.49, None),
    (-2.305, 0.63, (1.53463, 56.22)),
    (-0.949, 0.27, None),
    (5.894, 0.43, (1.53463, 56.22)),  # 10
    (1.097, 0.62, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.947, 1.73926e-02, 1.73904e-02, -4.66447e-03, 0.0, 0.0),
    3: (0.076, -1.11541e-02, 1.72217e-01, -2.32228e-01, 8.61042e-02, 0.0),
    4: (-34.106, -1.02241e-01, 3.53432e-01, -4.68458e-01, 1.88533e-01, 0.0),
    5: (-8.046, -6.98161e-04, 2.1168e-01, -2.73586e-01, 1.15204e-01, 0.0),
    6: (-37.662, 2.04232e-02, -9.25024e-02, 8.9444e-02, -3.01788e-02, 0.0),
    7: (-94.854, -8.84589e-03, -1.83717e-02, -2.34008e-02, 1.35782e-02, 0.0),
    8: (-0.651, -4.3769e-03, 3.74029e-02, -1.6302e-02, -9.45924e-03, 2.37869e-03),
    9: (-2.207, -6.80801e-03, -2.32755e-02, 3.07158e-02, -7.09722e-03, -2.22422e-04),
    10: (-508.945, -3.78877e-02, 1.19698e-03, 1.02665e-03, -1.62292e-04, 5.0318e-06),
    11: (-7.412, -4.98596e-02, 1.19625e-02, -3.04503e-03, 3.63173e-04, -1.93274e-05),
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

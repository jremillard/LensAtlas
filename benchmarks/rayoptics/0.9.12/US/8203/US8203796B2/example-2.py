"""US8203796B2/example-2: miniature camera lens, 5 elements, 4.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.28 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.562, 0.62, (1.54454, 55.93)),
    (-5.723, 0.04, None),
    (5.33, 0.33, (1.63494, 23.91)),
    (1.462, 0.29, None),  # 5
    (-41.633, 0.34, (1.60352, 28.21)),
    (-6.459, 0.51, None),
    (-2.971, 0.33, (1.60352, 28.21)),
    (-1.697, 0.58, None),
    (-1.453, 0.81, (1.54454, 55.93)),  # 10
    (-7.483, 0.25, None),
    (0.0, 0.2, (1.51633, 64.14)),
    (0.0, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.251, -6.57688e-03, -1.08256e-02, -2.88799e-02, -5.91158e-03),
    3: (5.554, 6.34805e-02, -1.12391e-01, 1.01639e-01, -5.33485e-02),
    4: (-171.109, 5.52591e-02, -5.59237e-02, 1.30568e-01, -5.13041e-02),
    5: (-0.238, -1.73099e-01, 2.88831e-01, -2.17465e-01, 1.23197e-01),
    6: (43.598, -8.87746e-02, -7.59662e-02, 2.87338e-01, -1.19189e-01),
    7: (25.501, -5.60907e-02, -6.79959e-02, 1.24828e-01, 3.11344e-02),
    8: (0.363, -4.35137e-02, -4.64459e-02, -8.27315e-03, 1.12264e-03),
    9: (0.173, 6.74807e-02, 1.99499e-02, -6.40927e-03, 1.56685e-03),
    10: (-1.578, 5.99798e-02, -8.31077e-03, 7.03202e-04, -5.05168e-05),
    11: (-200.0, -2.41208e-02, -7.90557e-04, -3.92103e-04, 4.61755e-05),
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

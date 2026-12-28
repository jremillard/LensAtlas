"""US6999242B2/example-14: camera lens, 7 elements, 1 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.701, 0.21, (1.8061, 40.7)),  # 1
    (0.876, 0.28, None),
    (1.641, 0.31, (1.84666, 23.9)),
    (7.676, 2.58, None),
    (0.0, 0.11, None),  # 5: stop
    (0.797, 0.37, (1.7433, 49.3)),
    (38.519, 0.08, (1.647689, 33.8)),
    (0.674, 0.09, None),
    (2.419, 0.07, (1.84666, 23.9)),
    (1.359, 0.25, (1.603112, 60.6)),  # 10
    (-2.632, 0.72, None),
    (3.108, 0.24, (1.58913, 61.3)),
    (-25.016, 0.42, None),
    (0.0, 0.43, (1.51633, 64.1)),
    (0.0, 0.443921, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.25821, 2.69487e-01, -1.72442e-01, 1.53228e-01, -1.20333e-01, 4.19943e-02),
    6: (-0.0988795, -7.77363e-02, -4.83226e-02, -1.6917e-01, 7.89854e-03, 0.0),
    12: (-2.86549, -2.1954e-02, 1.90603e-01, -6.03124e-01, 7.172e-01, -5.2966e-02),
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

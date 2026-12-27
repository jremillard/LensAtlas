"""US8508865B2/table-1: miniature camera lens, 4 elements, 3.526 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.526 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.612, 0.584, (1.544, 56.1)),
    (-6.718, 0.06, None),
    (34.776, 0.33, (1.64, 23.4)),
    (2.369, 0.804, None),  # 5
    (-2.309, 0.586, (1.544, 56.1)),
    (-0.845, 0.093, None),
    (3.264, 0.403, (1.544, 56.1)),
    (0.858, 0.5, None),
    (0.0, 0.3, (1.517, 64.17)),  # 10
    (0.0, 0.641, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.87753, 2.3787e-03, -2.0823e-03, -3.288e-02, -1.4124e-02, 0.0),
    3: (-260.49, -4.5064e-02, -1.1565e-01, 1.9068e-01, -7.3006e-02, 0.0),
    4: (0.0, 8.468e-02, -3.1523e-01, 5.0741e-01, -1.7976e-01, 0.0),
    5: (4.6525, 2.974e-02, -1.3924e-01, 1.5978e-01, -4.2234e-02, 0.0),
    6: (-1.1331, 2.3652e-02, -1.228e-01, 1.1539e-01, -7.378e-02, 2.6379e-02),
    7: (-3.9393, -1.2801e-01, 3.1006e-02, -3.6571e-03, 2.0234e-02, -4.7615e-03),
    8: (0.51145, -2.088e-01, 6.7472e-02, 5.9491e-03, -8.0924e-03, 1.2442e-03),
    9: (-6.0999, -1.2662e-01, 5.1293e-02, -1.6832e-02, 3.4268e-03, -3.3912e-04),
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

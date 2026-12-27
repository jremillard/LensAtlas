"""US9207432B2/example-5: miniature camera lens, 5 elements, 3.912 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.912 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.23, None),  # 1: stop
    (1.40768, 0.522, (1.535, 56.3)),
    (15.07152, 0.087, None),
    (-5.342, 0.206, (1.634, 23.8)),
    (27.67127, 0.366, None),  # 5
    (-39.76745, 0.382, (1.53, 55.8)),
    (-2.95738, 0.223, None),
    (-0.97863, 0.198, (1.614, 25.6)),
    (-1.05381, 0.547, None),
    (-39.93006, 0.973, (1.53, 55.8)),  # 10
    (2.15327, 0.349, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.2090458, -1.8093115e-03, -1.5276355e-02, -5.3581141e-02, 2.9743617e-02, 2.7917265e-02, -1.5778524e-01, 0.0),
    3: (0.0, -1.8694638e-02, -7.1313105e-02, 6.9892753e-04, -1.2616625e-01, 4.0422806e-02, 3.7327853e-02, 0.0),
    4: (-6.6482034, 1.2130866e-01, -8.0366786e-02, 7.5568247e-02, -5.5056141e-02, -5.0416695e-02, 1.2789176e-01, 0.0),
    5: (84.293931, 1.9368012e-01, -4.2265608e-02, 1.5651505e-01, 1.1759901e-02, 1.152484e-01, -1.7324732e-01, 0.0),
    6: (0.0, -5.3908649e-02, -5.4619219e-02, 5.6407796e-02, 4.3192537e-02, -1.7673078e-02, 7.9957518e-02, -6.0751676e-02),
    7: (0.614148, 3.7279874e-02, -2.634792e-02, -3.413529e-02, 1.3869914e-02, -1.9312685e-02, 3.0018023e-02, 0.0),
    8: (-1.81923315, 1.2513876e-01, -1.9666419e-02, 7.6553848e-02, -1.0262331e-01, 3.0357205e-02, 1.6099871e-02, -1.1055942e-02),
    9: (-0.68143331, 1.4411273e-01, -8.5274684e-03, 5.3503088e-02, 8.438079e-03, -9.0759685e-03, -4.5817979e-03, 1.4438454e-03),
    10: (619.04073, -2.1398202e-01, 7.1065388e-02, -2.284596e-02, 1.8991543e-03, 1.4529685e-03, 2.8961256e-04, -1.0250804e-04),
    11: (-8.7284915, -7.2405841e-02, 2.1664946e-02, -4.5921856e-03, 2.1140092e-04, 7.6780048e-05, -1.0194932e-05, 0.0),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

"""US10551617B2/example-2: miniature camera lens, 3 elements, 3.26 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -4.664
STOP = 1
EPD = 3.26 / 1.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.374, 1.84, (1.497, 81.54)),
    (6.85, 0.3, (1.63387, 23.38)),
    (1.549, 2.45, (1.7432, 49.29)),
    (-7.047, 1.03, None),  # 5
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.134, 8.6777e-03, -9.9246e-04, 1.15814e-03),
    3: (2.721, 1.08845e-02, -2.12218e-02, 0.0),
    4: (-1.754, -4.11515e-02, 2.70527e-02, -7.55573e-03),
    5: (-43.536, -4.97411e-04, 3.08807e-03, -4.63179e-05),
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
sm.ifcs[-1].profile_cv = 1 / IMAGE_RADIUS
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

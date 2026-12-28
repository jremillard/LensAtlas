"""US10295787B2/example-6: wide-angle lens, 4 elements, 0.7 mm, f/5.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -15.0
STOP = 5
EPD = 0.7 / 5.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.817, 0.9, (1.883, 40.76)),  # 1
    (2.522, 3.07, None),
    (-3.438, 6.0, (1.80625, 40.91)),
    (-3.697, 1.93, None),
    (0.0, 0.78, None),  # 5: stop
    (2.067, 1.79, (1.497, 81.54)),
    (-0.86, 0.5, (1.80625, 40.91)),
    (-1.438, 0.2, None),
    (0.0, 1.2, (1.51633, 64.14)),
    (0.0, 0.5, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.60187e-02, -5.07766e-03, 3.76355e-04),
    4: (-8.856, -1.6191e-02, 2.66712e-03, -1.96497e-04),
    6: (0.0, 8.72028e-02, -1.45021e-03, 5.65187e-02),
    8: (-0.613, 1.20896e-01, -5.03443e-02, 1.92782e-02),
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
print(json.dumps(out))

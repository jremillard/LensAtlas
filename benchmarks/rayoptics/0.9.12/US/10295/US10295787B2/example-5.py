"""US10295787B2/example-5: wide-angle lens, 4 elements, 1.59 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -4.5
STOP = 5
EPD = 1.59 / 1.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.0, 0.6, (1.72916, 54.68)),  # 1
    (4.314, 4.28, None),
    (100.0, 3.37, (1.61441, 25.11)),
    (-5.369, 0.5, None),
    (0.0, 0.23, None),  # 5: stop
    (3.823, 1.6, (1.80625, 40.91)),
    (-1.512, 0.5, (1.92286, 18.9)),
    (-3.926, 1.92, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.2056e-03, -1.57519e-04, 2.06857e-05),
    4: (0.0, 1.12963e-03, 0.0, 0.0),
    6: (0.0, -1.81291e-03, 0.0, 0.0),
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

"""US10295787B2/example-3: wide-angle lens, 3 elements, 1.6 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -6.0
STOP = 5
EPD = 1.6 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.0, 0.6, (1.72916, 54.68)),  # 1
    (3.572, 3.65, None),
    (-37.653, 2.5, (1.61441, 25.11)),
    (-5.482, 2.05, None),
    (0.0, 0.23, None),  # 5: stop
    (2.705, 1.3, (1.5255, 55.2)),
    (-3.106, 2.36, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.12859e-03, -9.47285e-05, 0.0),
    4: (0.0, -1.93646e-04, 0.0, 0.0),
    6: (0.0, -1.85874e-02, 0.0, 0.0),
    7: (0.0, -1.2174e-03, 7.08245e-03, -2.62091e-03),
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

"""US9661199B2/table-3: miniature camera lens, 3 elements, 4.7 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -9.55
STOP = 3  # not given in the patent
EPD = 4.7 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.41, 0.607, (1.63, 23)),  # 1
    (2.32, 0.259, None),
    (0.0, 0.188, None),  # 3: stop
    (-12.05, 0.32, (1.63, 23)),
    (3.2, 0.051, None),  # 5
    (5.79, 0.709, (1.8, 45.5)),
    (-2.55, 4.116, None),
    (0.0, 0.1, (1.52, 64.2)),
    (0.0, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.969, 3.12e-03, -3.25e-03, -2.62e-04, -5.79e-04),
    2: (-0.622, 6.7e-03, -4.25e-03, 3.92e-04, -2.38e-03),
    4: (-0.983, -1.04e-01, 4.31e-02, -2.04e-02, 2.74e-03),
    5: (0.32, -9.63e-02, 3.48e-02, -1.68e-02, 5.42e-03),
    6: (-0.879, -7.94e-03, -1.4e-02, 4.82e-03, 1.96e-04),
    7: (1.0, 3.24e-03, 1.17e-03, 4.02e-04, -6.42e-05),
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

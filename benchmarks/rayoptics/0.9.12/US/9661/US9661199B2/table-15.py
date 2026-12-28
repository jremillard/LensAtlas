"""US9661199B2/table-15: camera lens, 4 elements, 36.5 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -75.73349
STOP = 5  # not given in the patent
EPD = 36.5 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.72, 3.939, (1.8, 45.5)),  # 1
    (58.37, 0.05, None),
    (19.71, 1.7, (1.63, 23)),
    (13.23, 4.138, None),
    (0.0, 3.529, None),  # 5: stop
    (-72.43, 3.189, (1.63, 23)),
    (41.38, 1.321, None),
    (173.3, 5.133, (1.8, 45.5)),
    (-21.66, 23.06, None),
    (0.0, 0.7, (1.52, 64.2)),  # 10
    (0.0, 3.24, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0593, 8.62e-06, -1.8e-08, 4.38e-10, -1.46e-13),
    2: (1.0, 1.54e-05, 2.02e-08, -4.98e-10, 1.28e-12),
    3: (-1.0, -8.24e-05, 1.08e-06, -8.4e-09, 2.4e-11),
    4: (-0.435, -1.12e-04, 1.25e-06, -9.03e-09, 2.96e-11),
    6: (1.0, -1.85e-04, 6.47e-07, -2.38e-09, -6.57e-12),
    7: (-1.0, -1.41e-04, 7.37e-07, -2.21e-09, 2.35e-12),
    8: (1.0, -6.67e-06, -1.01e-07, 9.52e-10, -2.29e-12),
    9: (0.8, 7.72e-06, 6.27e-08, -3.29e-10, 2.55e-12),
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

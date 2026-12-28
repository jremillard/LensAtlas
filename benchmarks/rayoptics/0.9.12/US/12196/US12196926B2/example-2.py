"""US12196926B2/example-2: wide-angle lens, 7 elements, 10.6 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 10.6 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.07, 4.8, (1.536, 56)),  # 1
    (7.12, 3.43, None),
    (-40.84, 1.5, (1.583, 59.4)),
    (11.76, 5.45, None),
    (24.16, 2.8, (1.589, 61.2)),  # 5
    (-13.78, 2.92, None),
    (0.0, 2.5, None),
    (0.0, 2.5, None),  # 8: stop
    (0.0, 0.1, None),
    (50.71, 3.0, (1.694, 53.2)),  # 10
    (-14.49, 0.2, None),
    (14.39, 2.95, (1.595, 67.7)),
    (-7.3, 0.81, (2.001, 29.1)),
    (302.78, 2.4, None),
    (74.69, 6.0, (1.536, 56)),  # 15
    (-95.42, 1.6, None),
    (0.0, 1.08, (1.517, 64.2)),
    (0.0, 0.96, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.03505, -2.866e-04, -2.441e-06, -1.584e-09, 3.108e-10, -1.95e-12),
    2: (0.0, -4.241e-04, -6.171e-06, 4.986e-07, -1.593e-08, 2.373e-10),
    15: (1.0, 9.04e-05, 1.135e-05, -7.992e-07, 3.482e-08, -4.734e-10),
    16: (0.0, -4.157e-03, 1.812e-04, -4.979e-06, 8.383e-08, -5.717e-10),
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

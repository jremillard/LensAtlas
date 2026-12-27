"""US9429741B2/embodiment-1: camera lens, 13 elements, 21.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 21.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.62, 2.5, (1.805, 25.4)),  # 1
    (25.53, 7.59, None),
    (75.8, 3.0, (1.531, 55.9)),
    (31.32, 16.3, None),
    (-30.46, 2.0, (1.487, 70.2)),  # 5
    (67.66, 5.01, None),
    (264.92, 4.55, (1.806, 33.3)),
    (-56.77, 35.45, None),
    (0.0, 5.03, None),  # 9: stop
    (47.3, 2.35, (1.487, 70.2)),  # 10
    (55.12, 15.57, None),
    (50.39, 4.2, (1.834, 37.2)),
    (-5389.26, 6.28, None),
    (0.0, 19.39, None),
    (-150.01, 1.3, (1.806, 33.3)),  # 15
    (18.79, 8.4, (1.618, 63.3)),
    (-30.81, 1.21, None),
    (-20.49, 1.3, (1.805, 25.4)),
    (-570.14, 0.52, None),
    (120.54, 7.6, (1.497, 81.5)),  # 20
    (-23.89, 1.57, None),
    (-95.95, 1.85, (1.8, 29.8)),
    (30.03, 9.25, (1.805, 25.4)),
    (-67.24, 1.0, None),
    (62.41, 3.7, (1.805, 25.4)),  # 25
    (281.63, 2.3, None),
    (0.0, 30.0, (1.516, 64.1)),
    (0.0, 1.9, None),
    (0.0, 17.7, (1.805, 25.4)),
    (0.0, 5.0, None),  # 30
    (0.0, 2.3, (1.516, 64.1)),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.73e-05, -3.17e-08, 2.98e-11, -1.13e-16, -3.59e-19, 6.86e-22),
    4: (0.0, 1.22e-05, -3.39e-08, -1.53e-11, 1.31e-15, -5.79e-18, 7.26e-21),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl / 1.516}
# From surface 26, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[25:-1])
)
print(json.dumps(out))

"""US11835790B2/example-3: camera lens, 19 elements, 34 mm, f/1.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 34 / 1.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-200.6278, 2.5, (1.48749, 70.2)),  # 1
    (32.302, 7.87, None),
    (407.22, 3.09, (1.883, 40.8)),
    (-283.116, 9.23, None),
    (-36.919, 3.52, (1.54814, 45.8)),  # 5
    (193.736, 13.39, (1.883, 40.8)),
    (-48.721, 1.41, None),
    (-39.862, 3.58, (1.78472, 25.7)),
    (-90.63, 0.2, None),
    (88.84, 7.2, (1.83481, 42.7)),  # 10
    (-136.601, 10.9, None),
    (72.719, 6.82, (1.883, 40.8)),
    (-134.794, 0.2, None),
    (-230.141, 6.94, (1.53775, 74.7)),
    (-38.462, 2.62, (1.66565, 35.6)),  # 15
    (163.474, 2.13, None),
    (0.0, 3.84, None),  # 17: stop
    (-68.31, 1.2, (1.66565, 35.6)),
    (19.157, 1.0, (1.60401, 20.8)),
    (19.879, 11.99, (1.59522, 67.7)),  # 20
    (-99.232, 2.01, None),
    (-41.91, 1.5, (1.66565, 35.6)),
    (-669.65, 0.2, None),
    (62.047, 7.24, (1.95375, 32.3)),
    (-51.659, 0.2, None),  # 25
    (-1006.555, 5.05, (1.497, 81.5)),
    (-41.718, 1.5, (1.69895, 30.1)),
    (182.894, 1.56, None),
    (-242.87, 1.5, (1.60342, 38)),
    (111.244, 1.51, (1.85896, 22.7)),  # 30
    (111.695, 0.81, None),
    (74.477, 3.81, (1.854, 40.4)),
    (-262.535, 19.46, None),
    (0.0, 1.3, (1.559, 60)),
    (0.0, 0.66, None),  # 35
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.40003e-06, 1.43452e-10, 7.93768e-13, 0.0),
    2: (0.0, -1.79587e-06, -2.98375e-09, 2.99392e-12, 0.0),
    32: (0.0, -7.48301e-06, -2.39211e-10, -1.60827e-10, 3.8748e-13),
    33: (0.0, 1.2508e-06, 5.00161e-09, -1.60849e-10, 3.94729e-13),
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
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[32:-1])
)
print(json.dumps(out))

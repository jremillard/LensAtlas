"""US10663705B2/example-3: camera lens, 12 elements, 16.66 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.66 / 1.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.316, 1.5, (1.51633, 64.14)),  # 1
    (15.0, 8.82, None),
    (46.333, 4.65, (1.84666, 23.78)),
    (-78.364, 1.24, (1.437, 95)),
    (17.0, 10.34, None),  # 5
    (-17.875, 2.1, (1.59551, 39.24)),
    (25.0, 5.87, (1.618, 63.33)),
    (-46.136, 1.1, None),
    (0.0, 1.4, None),  # 9: stop
    (37.313, 6.31, (1.7432, 49.34)),  # 10
    (-37.245, 0.2, None),
    (49.882, 6.77, (1.437, 95)),
    (-33.353, 2.07, None),
    (-295.867, 1.2, (1.85478, 24.8)),
    (21.368, 8.35, None),  # 15
    (33.561, 5.5, (1.79952, 42.22)),
    (-217.693, 2.6, None),
    (119.921, 2.0, (1.883, 40.76)),
    (63.052, 3.18, None),
    (-109.338, 3.0, (1.51633, 64.14)),  # 20
    (-32.214, 3.67, None),
    (31.684, 3.0, (1.883, 40.76)),
    (45.758, 10.26, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.32, 1.54598e-07, -7.63147e-09, 0.0),
    10: (0.0, -7.99511e-06, 9.67542e-09, 0.0),
    11: (0.0, 1.31647e-05, 4.53645e-09, 3.39285e-11),
    21: (0.0, 1.49626e-05, 8.34024e-09, 0.0),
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

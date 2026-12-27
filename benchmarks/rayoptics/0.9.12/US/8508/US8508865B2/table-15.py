"""US8508865B2/table-15: miniature camera lens, 4 elements, 3.528 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.528 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.656, 0.579, (1.544, 56.1)),
    (-6.463, 0.059, None),
    (26.958, 0.329, (1.64, 23.4)),
    (2.451, 0.82, None),  # 5
    (-2.532, 0.617, (1.544, 56.1)),
    (-0.858, 0.084, None),
    (3.366, 0.386, (1.544, 56.1)),
    (0.851, 0.5, None),
    (0.0, 0.3, (1.517, 64.17)),  # 10
    (0.0, 0.641, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.93193, 4.7424e-04, -8.7026e-03, -3.4025e-02, -1.4447e-02, 0.0),
    3: (-247.08, -4.6403e-02, -1.2136e-01, 1.8438e-01, -7.5827e-02, 0.0),
    4: (0.0, 8.4363e-02, -3.1733e-01, 5.0411e-01, -1.8449e-01, 0.0),
    5: (4.7195, 2.9598e-02, -1.4043e-01, 1.5992e-01, -3.9558e-02, 0.0),
    6: (-0.85414, 2.1107e-02, -1.2331e-01, 1.1483e-01, -7.3989e-02, 2.6098e-02),
    7: (-4.0378, -1.272e-01, 3.1153e-02, -4.227e-03, 2.0204e-02, -4.762e-03),
    8: (0.52724, -2.0866e-01, 6.7532e-02, 5.9754e-03, -8.0801e-03, 1.2502e-03),
    9: (-5.9896, -1.266e-01, 5.1414e-02, -1.6818e-02, 3.4291e-03, -3.3886e-04),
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

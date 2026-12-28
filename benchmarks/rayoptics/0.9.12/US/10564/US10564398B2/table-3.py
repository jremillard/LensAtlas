"""US10564398B2/table-3: wide-angle lens, 6 elements, 1.85 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.85 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.2, 1.3, (1.54, 56.1)),  # 1
    (1.4, 2.7, None),
    (-4.6, 0.5, (1.54, 56.1)),
    (55.7, 0.1, None),
    (8.3, 2.4, (1.66, 20.4)),  # 5
    (-6.0, 0.3, None),
    (0.0, 0.3, None),  # 7: stop
    (6.6, 1.3, (1.44, 95.1)),
    (-2.8, 0.1, None),
    (-9.3, 0.5, (1.66, 20.4)),  # 10
    (3.3, 0.2, None),
    (3.6, 2.2, (1.54, 56.1)),
    (-3.2, 0.9, None),
    (0.0, 0.2, (1.52, 64.1)),
    (0.0, 2.7, None),  # 15
    (0.0, 0.4, (1.52, 64.1)),
    (0.0, 0.1, None),
    (0.0, -0.179507, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-37.0, 1.6e-04, 4.4e-06, 5.4e-09, 0.0),
    2: (-0.95, -2.8e-03, 2.5e-03, -2.3e-04, -1.4e-06),
    3: (-11.0, -2.1e-02, 5.9e-03, -6e-04, 2.2e-05),
    4: (0.0, -1.7e-02, 1.2e-02, -2e-03, 2.8e-04),
    5: (-83.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.3, 0.0, 0.0, 0.0, 0.0),
    10: (18.0, -1.7e-02, 3e-03, -5.6e-04, 0.0),
    11: (0.17, -3.8e-02, 1e-02, -1.8e-03, 1.2e-04),
    12: (-0.3, -2.8e-02, 5.4e-03, -6.4e-04, 3e-05),
    13: (-0.75, -5.8e-05, -5.1e-04, 3.3e-05, 0.0),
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

"""US10197779B2/embodiment-2: wide-angle lens, 9 elements, 2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 2 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.739, 1.25, (1.7725, 49.6)),  # 1
    (11.637, 3.01, None),
    (14.589, 1.0, (1.95906, 17.5)),
    (8.566, 4.89, None),
    (8.545, 1.0, (1.76802, 49.2)),  # 5
    (3.33, 5.07, None),
    (-8.737, 0.6, (1.59522, 67.7)),
    (10.806, 5.67, (2.00069, 25.5)),
    (-14.548, 1.87, None),
    (0.0, 1.1, None),  # 10: stop
    (5.558, 4.86, (1.497, 81.5)),
    (-5.56, 0.54, None),
    (-4.083, 0.4, (1.85478, 24.8)),
    (11.045, 2.71, (1.497, 81.5)),
    (-6.148, 1.24, None),  # 15
    (9.09, 3.98, (1.55332, 71.7)),
    (-7.14, 1.46, None),
    (0.0, 1.6, (1.5163, 64.1)),
    (0.0, 2.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.337697, 0.0, -6.93664e-05, 1.99836e-06, -2.02822e-08),
    6: (-1.03997, 1.46726e-03, -9.52085e-05, -1.69641e-06, 2.26511e-07),
    16: (-1.06802, -7.50562e-04, 2.07296e-05, -1.04976e-06, 1.28819e-08),
    17: (-0.665735, 6.1606e-04, -1.49996e-05, 0.0, 0.0),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))

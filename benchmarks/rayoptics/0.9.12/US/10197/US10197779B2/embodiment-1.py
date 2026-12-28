"""US10197779B2/embodiment-1: wide-angle lens, 9 elements, 2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 2 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.64, 1.25, (1.7725, 49.6)),  # 1
    (10.334, 3.08, None),
    (13.519, 1.0, (1.95906, 17.5)),
    (7.083, 4.69, None),
    (8.181, 1.0, (1.76802, 49.2)),  # 5
    (3.33, 3.0, None),
    (-13.041, 0.6, (1.59522, 67.7)),
    (8.521, 6.87, (2.00069, 25.5)),
    (-15.485, 1.65, None),
    (0.0, 1.1, None),  # 10: stop
    (5.634, 4.46, (1.497, 81.5)),
    (-5.636, 0.51, None),
    (-4.287, 0.4, (1.85478, 24.8)),
    (10.208, 2.72, (1.497, 81.5)),
    (-6.064, 0.33, None),  # 15
    (9.089, 3.52, (1.55332, 71.7)),
    (-7.138, 1.46, None),
    (0.0, 1.6, (1.5163, 64.1)),
    (0.0, 2.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.74182, 0.0, -5.36705e-05, 1.23192e-06, -3.06369e-09),
    6: (-1.16929, 1.39638e-03, -1.20156e-04, -1.51135e-06, 2.35477e-07),
    16: (-1.89973, -6.4575e-04, 2.02657e-05, -1.1409e-06, 1.46887e-08),
    17: (-0.798305, 7.08293e-04, -1.49882e-05, 0.0, 0.0),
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

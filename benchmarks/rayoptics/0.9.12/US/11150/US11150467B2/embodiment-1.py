"""US11150467B2/embodiment-1: wide-angle lens, 7 elements, 8.1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 8.1 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.855, 2.2, (1.76385, 48.49)),  # 1
    (11.031, 8.0, None),
    (13.33, 1.5, (1.53775, 74.7)),
    (8.15, 7.29, None),
    (-48.351, 6.58, (1.85025, 30.05)),  # 5
    (-26.933, 4.0, None),
    (0.0, 4.0, None),  # 7: stop
    (-38.065, 5.26, (1.4971, 81.56)),
    (-9.535, 1.12, None),
    (12.869, 1.5, (1.85025, 30.05)),  # 10
    (9.695, 9.98, (1.437, 95.1)),
    (-12.615, 1.5, (2.0509, 26.94)),
    (-38.769, 11.72, None),
    (0.0, 1.5, (1.51633, 64.14)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (62.4411, -1.54425e-04, -3.30729e-06, 0.0),
    9: (0.925963, 4.6588e-05, -1.63395e-08, 4.39179e-09),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))

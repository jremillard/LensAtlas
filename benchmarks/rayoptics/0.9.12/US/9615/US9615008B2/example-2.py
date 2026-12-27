"""US9615008B2/example-2: wide-angle lens, 8 elements, 3.51 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 3.51 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.7657, 0.8, (1.6968, 55.53)),  # 1
    (3.83, 1.2, None),
    (10.8644, 0.8, (1.755, 52.32)),
    (3.3704, 1.36, None),
    (-49.6642, 1.92, (1.92286, 18.9)),  # 5
    (-7.7781, 0.77, None),
    (-68.5705, 0.8, (1.92286, 18.9)),
    (8.6612, 0.2, None),
    (4.199, 2.2, (1.58913, 61.15)),
    (-4.3806, 1.47, None),  # 10
    (0.0, 1.94, None),  # 11: stop
    (-48.5595, 1.73, (1.834, 37.16)),
    (-6.0404, 0.5, None),
    (-3.3719, 0.8, (1.92286, 18.9)),
    (-7.9233, 0.11, None),  # 15
    (19.1003, 1.8, (1.741, 52.64)),
    (-20.8674, 0.5, None),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 1.56, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-2.303937, 4.9138049e-04, -3.5241245e-04, 6.2619988e-05, -7.1481101e-06),
    10: (-1.98426856, -1.9279385e-03, -4.0366994e-05, 9.0237765e-06, -2.516951e-06),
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

"""US9019634B2/example-14: camera lens, 6 elements, 0.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.3963, 1.65018, (1.883, 40.8)),  # 1
    (4.2083, 2.99994, None),
    (27.3125, 1.08708, (1.5339, 55.9)),
    (1.4325, 1.69437, None),
    (-20.3608, 1.87048, (1.6335, 23.6)),  # 5
    (-4.6215, 0.85933, None),
    (0.0, 0.22006, None),  # 7: stop
    (3.803, 2.38955, (1.6779, 55.3)),
    (-3.756, 0.43851, None),
    (-2.9681, 0.69014, (1.9229, 18.9)),  # 10
    (10.9073, 0.16461, None),
    (3.3067, 1.8543, (1.5339, 55.9)),
    (-1.9013, 0.0, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 2.19995, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 1.5199344e-03, -4.5767913e-04, -5.9666256e-04, -1.1240736e-04, 2.4188715e-04, -7.4207454e-05),
    4: (-1.0, -1.1380017e-02, -9.8252471e-04, 1.3745292e-03, 3.80519e-03, 8.2004911e-04, -4.8110527e-04),
    5: (-1.0, -8.2955667e-04, -2.8594539e-03, 6.1086088e-04, 1.3165747e-03, 6.4247393e-04, -4.0541629e-06),
    6: (-1.0, -9.8597186e-03, 6.2879381e-03, 8.4179728e-04, -1.1739429e-03, -7.5366509e-04, 6.0273236e-04),
    12: (-1.0, -4.8369955e-03, -4.8874721e-03, 5.8142545e-04, 1.3714685e-03, 5.7983922e-04, -1.3192975e-04),
    13: (-1.0, 9.9848537e-03, 1.3609662e-02, 2.5823992e-03, 1.8445168e-05, 5.5624718e-05, 4.2254966e-04),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))

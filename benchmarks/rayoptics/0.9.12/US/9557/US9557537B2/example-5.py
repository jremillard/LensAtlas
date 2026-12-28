"""US9557537B2/example-5: wide-angle lens, 17 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-6.2087, 0.6086, (1.491, 57.58)),  # 1: stop
    (-36.4724, 0.8669, None),
    (6.7712, 0.2607, (1.744, 44.78)),
    (2.5167, 1.4877, None),
    (-11.0026, 0.2608, (1.7725, 49.6)),  # 5
    (7.969, 2.548, None),
    (53.8672, 0.2608, (1.744, 44.78)),
    (5.6183, 1.0009, None),
    (-82.4081, 0.3261, (1.51742, 52.43)),
    (-10.4968, 1.3908, None),  # 10
    (10.4154, 0.5956, (1.69895, 30.13)),
    (-16.3905, 0.254, None),
    (10.1906, 0.7541, (1.51633, 64.14)),
    (-6.5577, 0.2319, None),
    (-6.3269, 0.2173, (1.618, 63.33)),  # 15
    (2.8482, 0.8982, (1.51742, 52.43)),
    (-29.007, 3.4233, None),
    (7.1973, 0.2173, (1.80518, 25.42)),
    (3.9632, 0.6474, (1.48749, 70.23)),
    (-5.0606, 0.0481, None),  # 20
    (3.3043, 0.2173, (1.48749, 70.23)),
    (6.7174, 0.3775, None),
    (-3.8789, 0.2174, (1.7725, 49.6)),
    (2.1612, 0.0549, None),
    (2.6188, 0.4201, (1.48749, 70.23)),  # 25
    (45.2489, 0.013, None),
    (2.4625, 0.73, (1.51633, 64.14)),
    (-3.2804, 0.026, None),
    (5.3565, 0.2173, (1.804, 46.57)),
    (1.5329, 0.0131, None),  # 30
    (1.5732, 0.607, (1.48749, 70.23)),
    (-8.6941, 3.8869, None),
    (0.0, 0.2608, (1.50847, 61.19)),
    (0.0, -0.008245, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A13
    1: (-0.2, 2.53891e-02, 2.36773e-02, -9.62687e-03, 6.32895e-04, 2.39436e-04, -1.30206e-05, -6.20677e-06, 8.06777e-08, 1.01798e-07, 3.6012e-09, -9.15384e-10),
    2: (-3.79783, 2.74749e-02, 1.74702e-02, -4.60556e-03, -5.11808e-04, -2.34153e-04, 9.97935e-05, 2.37665e-05, -8.85441e-07, -1.37785e-06, -4.34891e-07, 1.11337e-07),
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[31:-1])
)
print(json.dumps(out))

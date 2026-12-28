"""US9557537B2/example-6: wide-angle lens, 17 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-6.2283, 0.6104, (1.491, 57.58)),  # 1: stop
    (75.1107, 0.1499, None),
    (4.6955, 0.2615, (1.63854, 55.38)),
    (2.4654, 2.1098, None),
    (-10.4551, 0.3489, (1.7725, 49.6)),  # 5
    (5.1666, 2.2137, None),
    (-421.9807, 0.2615, (1.72342, 37.95)),
    (7.2146, 0.3489, None),
    (10.1557, 0.6103, (1.51633, 64.14)),
    (-20.9862, 1.3157, None),  # 10
    (52.4573, 0.5186, (1.64769, 33.79)),
    (-10.1439, 0.0263, None),
    (7.9654, 0.5617, (1.59551, 39.24)),
    (-4329.2449, 0.6659, None),
    (-74.7123, 0.218, (1.618, 63.33)),  # 15
    (3.5683, 0.4062, None),
    (3.7977, 0.9089, (1.51742, 52.43)),
    (-27.5652, 4.2384, None),
    (4.7609, 0.2944, (1.801, 34.97)),
    (2.6057, 0.633, (1.48749, 70.23)),  # 20
    (-5.9194, 0.2685, None),
    (-5.3885, 0.2179, (1.51633, 64.14)),
    (-3.9866, 0.2643, None),
    (-2.5201, 0.218, (1.7725, 49.6)),
    (2.4052, 0.0261, None),  # 25
    (2.5885, 0.4335, (1.48749, 70.23)),
    (-4.6984, 0.0262, None),
    (2.8264, 0.7856, (1.51633, 64.14)),
    (-3.1613, 0.0261, None),
    (12.9005, 0.2179, (1.804, 46.57)),  # 30
    (1.735, 0.0262, None),
    (1.8267, 0.4172, (1.618, 63.33)),
    (-8.7195, 3.8967, None),
    (0.0, 0.2616, (1.50847, 61.19)),
    (0.0, -0.007905, None),  # 35
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.2, 1.60562e-02, 2.65293e-02, -9.69716e-03, 3.77172e-04, 4.08532e-04, -5.20217e-05, -7.382e-06, 8.95192e-07, 2.27312e-07, -2.92209e-08),
    2: (-3.79783, 1.63755e-02, 2.12177e-02, -6.64306e-03, 1.18665e-04, 6.58843e-05, -8.53212e-06, 4.77439e-06, 1.29257e-08, -2.30226e-07, 2.22234e-08),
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
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[32:-1])
)
print(json.dumps(out))

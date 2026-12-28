"""US9557537B2/example-1: wide-angle lens, 17 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-6.2339, 0.6111, (1.491, 57.58)),  # 1: stop
    (-36.62, 0.2121, None),
    (6.463, 0.2618, (1.713, 53.87)),
    (2.1936, 1.9428, None),
    (-4.5949, 0.3492, (1.7725, 49.6)),  # 5
    (-82.0382, 2.1973, None),
    (22.6692, 0.3491, (1.801, 34.97)),
    (6.7254, 0.662, None),
    (189.8556, 0.5931, (1.51633, 64.14)),
    (-7.3481, 1.833, None),  # 10
    (25.0172, 0.6111, (1.71736, 29.52)),
    (-17.4883, 0.1587, None),
    (7.947, 0.5454, (1.51742, 52.43)),
    (-45.2934, 0.3153, None),
    (-18.3154, 0.2182, (1.618, 63.33)),  # 15
    (3.5197, 0.4066, None),
    (3.8078, 0.8087, (1.51742, 52.43)),
    (-11.5501, 3.9209, None),
    (25.6792, 0.2182, (1.801, 34.97)),
    (4.4693, 0.4889, (1.48749, 70.23)),  # 20
    (-4.9179, 0.0711, None),
    (12.236, 0.2209, (1.51633, 64.14)),
    (-5.7097, 0.235, None),
    (-3.0566, 0.5477, (1.7725, 49.6)),
    (2.1103, 0.0261, None),  # 25
    (2.2745, 0.4421, (1.48749, 70.23)),
    (-10.5175, 0.0261, None),
    (2.368, 0.6755, (1.51633, 64.14)),
    (-3.6725, 0.0261, None),
    (14.5344, 0.2181, (1.804, 46.57)),  # 30
    (1.6427, 0.0261, None),
    (1.7388, 0.4307, (1.58913, 61.14)),
    (-8.7293, 3.8807, None),
    (0.0, 0.2619, (1.50847, 61.19)),
    (0.0, -0.008263, None),  # 35
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.2, 2.35617e-02, 2.62012e-02, -9.44838e-03, 6.15118e-04, 2.21754e-04, -1.35923e-05, -4.90001e-06, -3.56069e-08, 5.47945e-08, 3.60075e-09),
    2: (-3.79783, 2.79988e-02, 1.33531e-02, -1.82872e-03, -8.20912e-04, -1.14104e-04, 1.08794e-05, 9.48372e-06, 1.43417e-06, 2.43244e-07, -1.5169e-07),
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

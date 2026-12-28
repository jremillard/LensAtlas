"""US9557537B2/example-3: wide-angle lens, 17 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-6.2259, 0.6103, (1.491, 57.58)),  # 1: stop
    (-36.5729, 0.1432, None),
    (5.682, 0.2615, (1.63854, 55.38)),
    (2.4975, 2.0323, None),
    (-7.9538, 0.3109, (1.7725, 49.6)),  # 5
    (5.4817, 1.6973, None),
    (54.63, 0.3487, (1.62299, 58.16)),
    (8.6925, 0.7728, None),
    (-27.9624, 0.5528, (1.51633, 64.14)),
    (-7.1216, 1.2025, None),  # 10
    (16.8686, 0.6588, (1.62588, 35.7)),
    (-10.8668, 0.1348, None),
    (13.1168, 0.4746, (1.48749, 70.23)),
    (-38.7199, 0.2412, None),
    (-40.9562, 0.2179, (1.618, 63.33)),  # 15
    (3.5805, 0.4061, None),
    (3.8837, 0.9331, (1.51742, 52.43)),
    (-15.7545, 4.4263, None),
    (9.6326, 0.2178, (1.801, 34.97)),
    (3.9908, 0.6198, (1.48749, 70.23)),  # 20
    (-5.5024, 0.1477, None),
    (-61.7265, 0.2179, (1.51633, 64.14)),
    (-7.8192, 0.3004, None),
    (-2.7176, 0.2179, (1.7725, 49.6)),
    (2.242, 0.0261, None),  # 25
    (2.3859, 0.4259, (1.48749, 70.23)),
    (-5.2299, 0.0261, None),
    (2.8413, 0.9282, (1.51633, 64.14)),
    (-3.1161, 0.0262, None),
    (11.408, 0.2179, (1.804, 46.57)),  # 30
    (1.7454, 0.0262, None),
    (1.8397, 0.3658, (1.618, 63.33)),
    (-8.7181, 3.8806, None),
    (0.0, 0.2615, (1.50847, 61.19)),
    (0.0, -0.00793, None),  # 35
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.2, 2.78066e-02, 1.98176e-02, -8.20734e-03, 6.43743e-04, 1.86718e-04, -1.75525e-05, -4.41106e-06, 2.0713e-07, 4.58316e-08, 3.70603e-09),
    2: (-3.79783, 3.23688e-02, 1.07966e-02, -3.19796e-03, -5.45205e-04, 3.72351e-05, 2.40233e-05, 3.10653e-06, -1.10505e-06, 1.25174e-07, -1.74649e-08),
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

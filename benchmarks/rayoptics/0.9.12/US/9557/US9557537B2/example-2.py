"""US9557537B2/example-2: wide-angle lens, 18 elements, 1 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-6.2285, 0.6105, (1.491, 57.58)),  # 1: stop
    (-36.5884, 0.3341, None),
    (5.8197, 0.2617, (1.63854, 55.38)),
    (2.308, 1.7186, None),
    (-7.2994, 0.2616, (1.7725, 49.6)),  # 5
    (4.692, 2.3652, None),
    (22.5769, 0.2616, (1.62299, 58.16)),
    (7.2057, 0.7494, None),
    (-112.5256, 0.5236, (1.51633, 64.14)),
    (-8.8009, 1.2217, None),  # 10
    (17.9259, 0.6134, (1.62588, 35.7)),
    (-9.6007, 0.0261, None),
    (8.3609, 0.5012, (1.48749, 70.23)),
    (-108.0512, 0.1934, None),
    (58.8898, 0.218, (1.618, 63.33)),  # 15
    (3.1581, 0.4063, None),
    (3.3678, 0.8047, (1.51742, 52.43)),
    (-35.3042, 3.5789, None),
    (9.8168, 0.218, (1.801, 34.97)),
    (3.4143, 0.6138, (1.48749, 70.23)),  # 20
    (-5.0181, 0.186, None),
    (-11.9019, 0.3201, (1.51633, 64.14)),
    (-2.0776, 0.0262, None),
    (-1.9449, 0.218, (1.7725, 49.6)),
    (2.0376, 0.0262, None),  # 25
    (2.2912, 0.455, (1.48749, 70.23)),
    (-8.2452, 0.0263, None),
    (2.4063, 0.6526, (1.48749, 70.23)),
    (-1.9244, 0.0261, None),
    (-1.9502, 0.2186, (1.62299, 58.16)),  # 30
    (-2.6782, 0.0261, None),
    (11.4965, 0.218, (1.801, 34.97)),
    (1.6709, 0.0263, None),
    (1.7723, 0.4215, (1.60342, 38.03)),
    (-8.7356, 3.9044, None),  # 35
    (0.0, 0.2617, (1.50847, 61.19)),
    (0.0, -0.008594, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-0.2, 2.46352e-02, 2.36638e-02, -9.2759e-03, 6.51962e-04, 2.36779e-04, -1.90717e-05, -5.89742e-06, -4.66676e-09, 8.20958e-08, 1.66618e-08),
    2: (-3.79783, 2.93307e-02, 1.20415e-02, -2.23278e-03, -7.70996e-04, -5.46235e-05, 1.70744e-05, 9.17279e-06, 6.25753e-07, 2.44572e-07, -1.4112e-07),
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
# From surface 35, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[34:-1])
)
print(json.dumps(out))

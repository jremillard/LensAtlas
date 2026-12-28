"""US12443007B2/example-3: wide-angle lens, 11 elements, 9.273 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 9.273 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.04646, 1.0, (1.883, 40.76)),  # 1
    (13.15783, 2.559, None),
    (31.83904, 2.0, (1.58313, 59.38)),
    (9.97237, 4.962, None),
    (31.76571, 1.0, (1.497, 81.54)),  # 5
    (9.75554, 5.843, None),
    (-21.62845, 1.543, (1.68948, 31.02)),
    (-17.14356, 1.5, None),
    (34.59414, 4.629, (1.51742, 52.43)),
    (12.27041, 5.097, (1.48749, 70.24)),  # 10
    (-14.42203, 1.572, None),
    (0.0, 8.937, None),  # 12: stop
    (32.89857, 2.0, (1.883, 40.76)),
    (10.86005, 2.43, (1.66382, 27.35)),
    (30.83061, 0.1, None),  # 15
    (15.92646, 3.813, (1.4971, 81.56)),
    (-33.90404, 0.1, None),
    (28.30507, 1.0, (1.92119, 23.96)),
    (10.20984, 5.68, (1.497, 81.54)),
    (-47.22514, 11.906, None),  # 20
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 2.386, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    3: (0.0, 2.9903819e-04, -1.4083778e-05, -1.2770152e-06, 7.1766822e-08, 6.9802344e-09, -6.2210845e-11, -3.674186e-11, 8.4409839e-13, 3.8980255e-14),
    4: (0.0, 2.893905e-04, -3.121056e-06, -3.1473533e-06, 2.918794e-07, -1.636254e-08, 7.4726634e-10, 7.6230249e-11, -1.3385784e-11, 1.9798736e-12),
    7: (0.0, -1.8614883e-04, 0.0, 1.3493076e-06, 0.0, 7.1095847e-09, 0.0, -2.6240897e-10, 0.0, 0.0),
    8: (0.0, -1.2821806e-04, 0.0, 1.3201336e-06, 0.0, -3.2913636e-09, 0.0, -1.3177004e-10, 0.0, 0.0),
    16: (0.0, 2.5425175e-05, 0.0, -1.4845341e-07, 0.0, 2.4701372e-09, 0.0, -3.5731229e-11, 0.0, 0.0),
    17: (0.0, 6.6694127e-05, 0.0, -1.7974378e-07, 0.0, 7.2336736e-10, 0.0, -3.5616886e-11, 0.0, 0.0),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))

"""US9323031B2/example-6: wide-angle lens, 7 elements, 2.11 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 2.11 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (144.1777, 1.09, (1.7433, 49.33)),  # 1
    (3.988, 1.3, None),
    (8.9022, 0.7, (1.7725, 49.6)),
    (2.4883, 1.08, None),
    (17.0253, 2.57, (1.92286, 20.88)),  # 5
    (-17.0253, 0.59, None),
    (6.847, 1.14, (1.92286, 20.88)),
    (3.3467, 0.11, None),
    (4.0003, 2.83, (1.66739, 51.47)),
    (-4.0003, 0.1, None),  # 10
    (0.0, 1.5, None),  # 11: stop
    (5.0756, 2.41, (1.497, 81.54)),
    (-5.0756, 0.17, None),
    (-3.613, 0.8, (1.95906, 17.47)),
    (-6.3912, 1.3, None),  # 15
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 0.62, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, 1.618167e-02, -6.990582e-03, 1.002364e-02, -7.285379e-03, 2.267006e-03, -1.055025e-04, -2.401201e-05, -4.225094e-05, 1.378468e-05, 6.738161e-08, -7.366189e-08, -1.412619e-07, 3.730547e-08, -1.060881e-08, 3.544318e-09, -5.43118e-10, 2.304405e-11, 8.470596e-13),
    2: (0.0, 2.098076e-02, -6.313129e-03, 9.827392e-03, -1.627143e-02, 1.462165e-02, 6.470903e-03, -1.80791e-02, 8.288594e-03, -6.38562e-04, 1.689505e-03, -1.711072e-03, 8.36284e-05, 3.211565e-04, -5.588769e-05, -3.361337e-05, 1.20868e-05, -8.495063e-07, -6.07911e-08),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))

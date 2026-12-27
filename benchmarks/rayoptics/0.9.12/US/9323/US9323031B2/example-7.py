"""US9323031B2/example-7: wide-angle lens, 7 elements, 2.2 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 2.2 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.5325, 1.32, (1.7433, 49.33)),  # 1
    (4.0192, 1.34, None),
    (10.194, 1.0, (1.7432, 49.34)),
    (2.6618, 1.08, None),
    (20.8193, 2.99, (1.92286, 20.88)),  # 5
    (-20.8193, 0.28, None),
    (5.2331, 1.08, (1.7552, 27.51)),
    (3.1768, 0.24, None),
    (4.1136, 3.18, (1.58913, 61.14)),
    (-4.1136, 0.16, None),  # 10
    (0.0, 1.05, None),  # 11: stop
    (4.7847, 2.44, (1.497, 81.54)),
    (-4.7847, 0.15, None),
    (-3.4471, 1.31, (1.95906, 17.47)),
    (-6.5834, 0.49, None),  # 15
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 1.62, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, 1.54732e-02, -1.881666e-02, 1.340662e-02, -8.804507e-04, -1.963644e-03, 2.325839e-04, 2.377615e-04, -3.281721e-05, -1.913305e-05, 2.636222e-06, 1.064677e-06, -1.538042e-07, -2.980324e-08, 2.409849e-09, 1.327585e-09, -2.048514e-10, 6.940348e-12, 9.328899e-14),
    2: (0.0, 1.35393e-02, 1.61317e-02, -7.068295e-02, 8.497499e-02, -3.533114e-02, 3.501855e-03, -3.339186e-03, 1.732856e-03, 1.386413e-03, -4.565792e-04, -3.682245e-04, 9.553801e-05, 4.0038e-05, -1.772752e-06, -6.335444e-06, 3.361039e-07, 4.519371e-07, -6.787867e-08),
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

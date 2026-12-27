"""US9335516B2/example-1: miniature camera lens, 5 elements, 4.007 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.007 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.0, 4.007, None),  # 1
    (0.0, -0.24, None),  # 2: stop
    (1.20078, 0.6, (1.544, 55.9)),
    (14.70467, 0.065, None),
    (-11.3648, 0.293, (1.632, 23.4)),  # 5
    (3.48146, 0.28, None),
    (-10.00069, 0.3, (1.632, 23.4)),
    (-6.71454, 0.58, None),
    (-2.21997, 0.423, (1.544, 55.9)),
    (-1.20934, 0.25, None),  # 10
    (-66.71067, 0.497, (1.544, 55.9)),
    (1.44624, 0.3, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 0.477, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-4.0398205, 2.8123464e-01, -4.472701e-02, -2.0373113e-01, 7.575986e-01, -9.7994474e-01, 5.8829212e-01),
    4: (-11.238544, 3.0173843e-02, -6.0410514e-02, 4.8982837e-01, -6.2076792e-01, -6.6940177e-01, 1.9123917e+00),
    5: (8.9999999, 8.8527938e-02, -2.142495e-01, 1.3345688e+00, -4.0585947e+00, 5.780972e+00, -2.7985604e+00),
    6: (8.999991, 3.9010611e-02, 5.6482622e-01, -2.3096596e+00, 6.1177885e+00, -8.8570822e+00, 5.9275059e+00),
    7: (8.9999998, -1.087011e-01, -5.7704049e-02, 2.1333147e-01, -9.238973e-01, 1.6733475e+00, -1.4260978e+00),
    8: (9.000009, -3.0962616e-02, -2.2876687e-01, 5.758703e-01, -7.6825828e-01, 5.0293816e-01, -1.2175845e-01),
    9: (2.0117596, 3.9554427e-02, -9.34314e-02, -3.1016047e-01, 5.9219638e-01, -3.8753059e-01, 9.8871445e-02),
    10: (-8.2546848, -2.0224009e-01, 2.5122519e-01, -4.983551e-01, 4.5557641e-01, -1.7661549e-01, 2.4680257e-02),
    11: (-20.999997, -1.004043e-01, -3.7213676e-03, 2.7156971e-02, -9.9388075e-03, 1.4893791e-03, -8.4045492e-05),
    12: (-13.363927, -7.4387761e-02, 2.7857575e-02, -8.85334e-03, 1.2848647e-03, -5.5218459e-05, -1.5012385e-06),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
print(json.dumps(out))

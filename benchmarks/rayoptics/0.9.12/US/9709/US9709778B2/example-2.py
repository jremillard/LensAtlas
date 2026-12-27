"""US9709778B2/example-2: wide-angle lens, 9 elements, 5.57 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 5.57 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.0976, 2.1002, (1.84661, 23.78)),  # 1
    (3.4845, 1.5206, None),
    (17.3747, 1.7787, (1.71736, 29.52)),
    (4.5631, 1.2618, None),
    (12.1618, 2.4443, (1.92287, 18.9)),  # 5
    (-6.2455, 1.7408, (1.71736, 29.52)),
    (10.2513, 0.3, None),
    (0.0, 0.4, None),  # 8: stop
    (9.8535, 2.5307, (1.51633, 64.06)),
    (-4.6098, 0.1, None),  # 10
    (-12.172, 3.3285, (1.603, 65.44)),
    (-4.0854, 1.5824, (1.7847, 26.29)),
    (-12.9717, 0.1, None),
    (21.554, 3.2754, (1.603, 65.44)),
    (-5.2287, 1.6779, (1.83481, 42.73)),  # 15
    (-9.827, 0.6025, None),
    (0.0, 0.964, (1.51633, 64.14)),
    (0.0, 8.3715, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (1.3794506, 2.6747136e-04, -1.6078283e-06, -8.5631968e-07, 7.230168e-08),
    10: (-0.34864653, 4.2601726e-04, 1.7783762e-05, -1.1699084e-06, 1.6188235e-07),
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))

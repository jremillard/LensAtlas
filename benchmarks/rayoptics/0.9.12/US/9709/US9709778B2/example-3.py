"""US9709778B2/example-3: wide-angle lens, 9 elements, 5.62 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 5.62 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.1738, 2.1, (1.78472, 25.68)),  # 1
    (3.283, 1.6573, None),
    (15.2874, 1.6746, (1.80518, 25.42)),
    (4.2077, 1.2388, None),
    (11.2187, 1.6596, (1.95906, 17.47)),  # 5
    (-6.9782, 1.1015, (1.76182, 26.52)),
    (8.9877, 0.2998, None),
    (0.0, 0.4, None),  # 8: stop
    (8.709, 3.122, (1.51633, 64.06)),
    (-4.3242, 0.1, None),  # 10
    (-12.2355, 3.511, (1.603, 65.44)),
    (-3.7874, 0.8, (1.72151, 29.23)),
    (-13.8172, 0.1, None),
    (23.5901, 3.0797, (1.603, 65.44)),
    (-4.9787, 1.5047, (1.83481, 42.73)),  # 15
    (-9.4006, 0.6025, None),
    (0.0, 0.964, (1.51633, 64.14)),
    (0.0, 8.2489, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.0104251, 4.9138462e-04, -1.3504726e-05, -4.4627627e-07, 1.5023368e-07),
    10: (-0.40047569, 3.8819966e-04, 2.6700965e-05, -3.9057996e-06, 4.0630642e-07),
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

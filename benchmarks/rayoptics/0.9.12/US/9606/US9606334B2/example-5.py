"""US9606334B2/example-5: wide-angle lens, 7 elements, 2.302 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 2.302 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.4935, 1.0, (1.50956, 56.5)),  # 1
    (2.764, 1.3, None),
    (9.4935, 1.0, (1.50956, 56.5)),
    (2.764, 1.3, None),
    (-10.3061, 2.5, (1.50596, 56.5)),  # 5
    (-8.0, 0.45, None),
    (3.3037, 0.75, (1.8, 29.9)),
    (2.6351, 0.4, None),
    (4.4585, 2.5, (1.50956, 56.5)),
    (-4.0654, 0.1, None),  # 10
    (0.0, 0.92, None),  # 11: stop
    (8.146, 2.3, (1.804, 46.6)),
    (-3.4346, 0.18, None),
    (-2.9953, 1.0, (1.92286, 18.9)),
    (-15.7174, 0.2, None),  # 15
    (0.0, 0.3, (1.51633, 64.1)),
    (0.0, 1.73, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.20608e-04, 4.23305e-08, 1.00712e-12, 1.81576e-17, 2.93434e-22),
    4: (0.0, 2.20608e-04, 4.23305e-08, 1.00712e-12, 1.81576e-17, 2.93434e-22),
    9: (0.0, -3.10808e-03, 6.03229e-09, 2.16407e-13, 1.59861e-18, 0.0),
    10: (0.0, -4.06696e-04, 5.63126e-08, 3.87544e-13, 1.67366e-18, 0.0),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))

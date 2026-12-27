"""US9606334B2/example-4: wide-angle lens, 7 elements, 2.397 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.397 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.2667, 0.75, (1.5345, 55.7)),  # 1
    (2.8419, 1.3, None),
    (14.4549, 1.0, (1.5345, 55.7)),
    (2.419, 1.2, None),
    (31.3361, 2.5, (1.5345, 55.7)),  # 5
    (-9.8855, 0.17, None),
    (0.0, 0.28, None),  # 7: stop
    (4.3648, 0.75, (1.85026, 32.3)),
    (3.0157, 0.2, None),
    (3.9751, 2.7, (1.5345, 55.7)),  # 10
    (-3.7399, 1.02, None),
    (5.2671, 2.38, (1.618, 63.4)),
    (-3.7569, 0.1, None),
    (-3.4754, 1.19, (1.92286, 20.9)),
    (-43.934, 0.2, None),  # 15
    (0.0, 0.3, (1.51633, 64.1)),
    (0.0, 1.73, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.092, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.52451e-06, 1.72383e-08, 4.92897e-13, 1.0585e-17),
    4: (0.0, 2.75594e-04, -5.18352e-10, -2.41649e-14, -3.6333e-19),
    10: (0.0, 6.68242e-04, -8.64328e-09, -6.21435e-14, -2.24531e-19),
    11: (0.0, 9.57207e-04, -6.00869e-09, 2.12425e-14, 5.3343e-19),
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

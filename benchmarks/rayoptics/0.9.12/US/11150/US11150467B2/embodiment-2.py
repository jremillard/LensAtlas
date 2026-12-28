"""US11150467B2/embodiment-2: wide-angle lens, 7 elements, 8.05 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 8.05 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.348, 2.2, (1.7725, 49.6)),  # 1
    (11.602, 8.36, None),
    (16.043, 1.5, (1.59522, 67.74)),
    (8.639, 8.43, None),
    (-127.111, 7.34, (1.85025, 30.05)),  # 5
    (-32.443, 4.0, None),
    (0.0, 4.0, None),  # 7: stop
    (-37.935, 5.08, (1.4971, 81.56)),
    (-9.832, 1.12, None),
    (12.99, 1.5, (1.85025, 30.05)),  # 10
    (10.208, 7.08, (1.437, 95.1)),
    (-11.612, 1.5, (2.001, 29.13)),
    (-37.657, 14.46, None),
    (0.0, 1.5, (1.51633, 64.14)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (62.5847, -1.19636e-04, -1.68125e-06, 0.0),
    9: (1.14514, 6.06644e-05, -4.08608e-08, 2.18193e-08),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))

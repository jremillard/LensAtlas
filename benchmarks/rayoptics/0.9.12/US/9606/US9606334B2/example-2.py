"""US9606334B2/example-2: wide-angle lens, 6 elements, 2.417 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.417 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (70.1237, 1.0, (1.5345, 55.7)),  # 1
    (2.972, 1.3, None),
    (29.5659, 1.0, (1.5345, 55.7)),
    (2.972, 1.3, None),
    (5.3181, 2.5, (1.5345, 55.7)),  # 5
    (34.6823, 0.65, None),
    (0.0, 0.1, None),  # 7: stop
    (6.6676, 2.87, (1.5345, 55.7)),
    (-4.5949, 1.02, None),
    (7.1855, 2.3, (1.72916, 54.7)),  # 10
    (-4.0949, 0.18, None),
    (-3.71, 1.0, (1.94595, 18)),
    (-24.4356, 0.2, None),
    (0.0, 0.3, (1.51633, 64.1)),
    (0.0, 1.73, None),  # 15
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.588, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.38109e-04, -6.20222e-08, -1.28599e-12, -2.26229e-17, 0.0),
    4: (0.0, 2.1065e-04, 7.56154e-08, 1.35389e-12, 2.105e-17, 2.4435e-22),
    8: (0.0, -2.09807e-03, -1.03999e-07, -1.02744e-12, -8.00465e-18, 0.0),
    9: (0.0, 1.94089e-03, 1.15053e-07, 1.35726e-12, 1.25006e-17, 0.0),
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

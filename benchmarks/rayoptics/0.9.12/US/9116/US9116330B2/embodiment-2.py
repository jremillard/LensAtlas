"""US9116330B2/embodiment-2: wide-angle lens, 6 elements, 2.75 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.75 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.846, 0.6, (1.6968, 55.5)),  # 1
    (4.609, 1.91, None),
    (16.69, 0.5, (1.72, 50.2)),
    (3.743, 3.24, None),
    (34.095, 1.0, (1.804, 46.6)),  # 5
    (-11.487, 1.1, None),
    (0.0, 2.33, None),  # 7: stop
    (40.117, 2.83, (1.55332, 71.7)),
    (-4.3, 0.4, None),
    (9.893, 4.34, (1.59522, 67.7)),  # 10
    (-4.28, 1.64, (1.92286, 18.9)),
    (-84.663, 0.97, None),
    (0.0, 1.3, (1.51633, 64.1)),
    (0.0, 1.031795, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -3.20074e-03, -1.5145e-05, -4.26332e-05, -1.1092e-06),
    9: (0.175006, 2.7422e-04, -8.78096e-05, 8.80016e-06, -1.50273e-06),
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

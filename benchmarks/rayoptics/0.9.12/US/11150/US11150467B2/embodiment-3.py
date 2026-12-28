"""US11150467B2/embodiment-3: wide-angle lens, 8 elements, 8.05 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 8.05 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.043, 2.2, (1.755, 52.32)),  # 1
    (10.972, 8.05, None),
    (16.238, 1.5, (1.59282, 68.63)),
    (8.975, 8.46, None),
    (-56.618, 6.7, (1.85025, 30.05)),  # 5
    (-25.741, 4.0, None),
    (0.0, 4.0, None),  # 7: stop
    (-36.732, 6.16, (1.4971, 81.56)),
    (-10.65, 1.12, None),
    (16.329, 1.4, (1.85025, 30.05)),  # 10
    (14.422, 6.07, (1.437, 95.1)),
    (-13.895, 0.24, None),
    (-12.74, 1.1, (2.0033, 28.27)),
    (-50.712, 0.25, None),
    (-625.576, 2.25, (1.437, 95.1)),  # 15
    (-26.985, 15.44, None),
    (0.0, 1.5, (1.51633, 64.14)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (52.6909, -5.71261e-05, 4.12322e-07, 0.0),
    9: (1.08114, 5.10417e-05, 3.13406e-07, 8.03706e-09),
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

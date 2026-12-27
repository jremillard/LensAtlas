"""US11886040B2/example-5: camera lens, 8 elements, 16 mm, f/1.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16 / 1.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.58172, 2.0, (1.83481, 42.7)),  # 1
    (29.20447, 17.3294, None),
    (102.49622, 3.0, (1.72, 50.2)),
    (35.37128, 26.618, None),
    (684.22791, 20.0, (1.58313, 59.4)),  # 5
    (-49.11435, 0.5, None),
    (45.57082, 10.0, (1.755, 52.3)),
    (-411.05153, 0.0, None),
    (0.0, 24.7768, None),  # 9: stop
    (-22.94586, 3.0, (1.95906, 17.5)),  # 10
    (71.12187, 3.0, None),
    (105.94925, 10.0, (1.801, 35)),
    (-28.5241, 0.1, None),
    (47.06154, 8.0, (1.6935, 53.2)),
    (-45.15446, 1.71479, None),  # 15
    (-74.36116, 2.0, (1.95906, 17.5)),
    (-148.96284, 15.0, None),
    (0.0, 3.6, (1.5168, 64.2)),
    (0.0, 0.6065, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 2.5120812e-05, -9.6032632e-06, 7.5164434e-08, -9.4767507e-09),
    15: (0.0, 3.1649914e-05, 2.5152374e-06, -3.315044e-07, 9.980692e-09),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))

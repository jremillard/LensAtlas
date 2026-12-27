"""US11886040B2/example-8: camera lens, 8 elements, 16.8 mm, f/1.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.8 / 1.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.97057, 2.0, (1.83481, 42.7)),  # 1
    (28.23134, 17.58719, None),
    (112.953, 3.0, (1.72, 50.2)),
    (38.95661, 26.90056, None),
    (-464.01498, 20.0, (1.58313, 59.4)),  # 5
    (-51.46885, 0.5, None),
    (44.35132, 10.0, (1.755, 52.3)),
    (-319.69725, 7.0, None),
    (0.0, 16.99804, None),  # 9: stop
    (-22.31631, 3.0, (1.92286, 18.9)),  # 10
    (62.08359, 3.0, None),
    (108.4712, 10.0, (1.801, 35)),
    (-28.13742, 0.1, None),
    (48.56699, 8.0, (1.8061, 40.9)),
    (-46.34674, 1.71479, None),  # 15
    (-73.2507, 2.0, (1.95906, 17.5)),
    (3430.06956, 15.0, None),
    (0.0, 3.6, (1.5168, 64.2)),
    (0.0, 3.06647, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 2.8676829e-05, -6.9069272e-06, 1.0716272e-07, -7.5124722e-09),
    15: (0.0, 3.38965e-05, 2.1968088e-06, -2.3263762e-07, 7.4935461e-09),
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

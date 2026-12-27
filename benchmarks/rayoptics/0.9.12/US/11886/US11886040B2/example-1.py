"""US11886040B2/example-1: camera lens, 8 elements, 16.4 mm, f/0.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.4 / 0.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.53351, 2.0, (1.83481, 42.7)),  # 1
    (25.97218, 6.4894, None),
    (582.21683, 3.0, (1.72, 50.2)),
    (41.34847, 26.89825, None),
    (210.53601, 20.0, (1.58313, 59.4)),  # 5
    (-48.5836, 0.5, None),
    (48.98875, 10.0, (1.755, 52.3)),
    (-3167.61343, 5.0, None),
    (0.0, 22.63881, None),  # 9: stop
    (-22.30331, 3.0, (1.95906, 17.5)),  # 10
    (73.88613, 3.0, None),
    (98.52309, 10.0, (1.801, 35)),
    (-30.25892, 0.1, None),
    (43.48329, 8.0, (1.6935, 53.2)),
    (-42.51341, 1.71479, None),  # 15
    (-65.69558, 2.0, (1.95906, 17.5)),
    (-90.68973, 15.0, None),
    (0.0, 3.6, (1.5168, 64.2)),
    (0.0, 2.50831, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 9.0694535e-06, -8.9190205e-06, 1.3947544e-07, -7.8986724e-09),
    15: (0.0, 1.5152694e-06, 5.0008283e-06, -2.245941e-07, 6.3532621e-09),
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

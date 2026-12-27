"""US9791665B2/example-2: camera lens, 11 elements, 16.423 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 16.423 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.799, 1.323, (1.59282, 68.62)),  # 1
    (15.61105, 3.416, None),
    (20.393, 1.3, (1.48749, 70.4)),
    (12.27578, 4.263, None),
    (28.64975, 1.3, (1.59282, 68.62)),  # 5
    (17.25869, 12.261, None),
    (24.54423, 2.671, (1.7555, 25.07)),
    (67.15651, 2.731, None),
    (45.44696, 5.149, (1.51118, 51.02)),
    (-17.58491, 1.3, (1.72151, 29.24)),  # 10
    (-26.1972, 4.537, None),
    (0.0, 2.622, None),  # 12: stop
    (-22.57627, 1.3, (1.844, 24.8)),
    (40.50564, 2.002, None),
    (46.91423, 3.799, (1.55332, 71.68)),  # 15
    (-35.24937, 0.15, None),
    (60.91254, 4.484, (1.59282, 68.62)),
    (-24.43053, 0.15, None),
    (2571.1942, 2.579, (1.67, 51.63)),
    (-40.12451, 1.0, None),  # 20
    (30.9466, 1.3, (1.49831, 65.13)),
    (15.86706, 22.363, None),
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 2.977, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -3.4017685e-05, -5.3255848e-07, 1.6413159e-08, -5.0887809e-10, 8.366306e-12, -8.0975816e-14, 4.2913217e-16, -1.0579084e-18, 5.0318999e-22),
    13: (0.0, -5.0368411e-05, 4.3623153e-08, -9.7382105e-10, 3.7464172e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 1.9111821e-05, -7.296068e-08, 2.5253312e-09, -2.5561932e-11, 5.3347742e-14, 8.5054372e-16, -4.6063377e-19, -5.330359e-20, 1.9371533e-22),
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))

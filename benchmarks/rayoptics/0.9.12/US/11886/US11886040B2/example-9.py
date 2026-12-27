"""US11886040B2/example-9: camera lens, 8 elements, 16.4 mm, f/0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.4 / 0.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.48575, 2.0, (1.83481, 42.7)),  # 1
    (26.01465, 6.27125, None),
    (180.27847, 3.0, (1.72, 50.2)),
    (33.15156, 29.99659, None),
    (518.38382, 20.0, (1.58313, 59.4)),  # 5
    (-45.30251, 0.5, None),
    (47.57602, 10.0, (1.755, 52.3)),
    (21014.60321, 7.0, None),
    (0.0, 20.44833, None),  # 9: stop
    (-23.25585, 3.0, (2.1042, 17)),  # 10
    (89.54463, 3.0, None),
    (119.38402, 10.0, (1.801, 35)),
    (-30.23344, 0.1, None),
    (48.37039, 8.0, (1.6935, 53.2)),
    (-41.27182, 1.71479, None),  # 15
    (-70.59538, 2.0, (2.1042, 17)),
    (-78.06544, 15.0, None),
    (0.0, 3.6, (1.5168, 64.2)),
    (0.0, 4.02156, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 5.8835577e-06, -9.9393326e-06, 1.5002933e-07, -8.4464704e-09),
    15: (0.0, -9.6259301e-06, 5.0144763e-06, -2.6483741e-07, 5.3929464e-09),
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

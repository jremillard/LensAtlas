"""US11886040B2/example-3: camera lens, 8 elements, 16.4 mm, f/1.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.4 / 1.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (81.52939, 2.0, (1.73779, 54.22)),  # 1
    (27.26458, 16.13348, None),
    (105.84028, 3.0, (1.63163, 34.88)),
    (33.26965, 27.2101, None),
    (-428.92544, 20.0, (1.58313, 59.37)),  # 5
    (-48.03573, 0.5, None),
    (44.10977, 10.0, (1.755, 52.32)),
    (-318.91376, -0.30786, None),
    (0.0, 24.97128, None),  # 9: stop
    (-21.89029, 3.0, (1.95906, 17.47)),  # 10
    (63.31814, 3.0, None),
    (107.30665, 10.0, (1.801, 34.97)),
    (-28.19416, 0.1, None),
    (47.12377, 8.0, (1.8061, 40.93)),
    (-45.81782, 1.71479, None),  # 15
    (-80.05048, 2.0, (1.95906, 17.47)),
    (-453.12967, 14.0, None),
    (0.0, 3.61667, (1.5168, 64.2)),
    (0.0, 1.80313, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 2.1745943e-05, -7.3733307e-06, 4.8455074e-08, -9.431111e-09),
    15: (0.0, 3.052088e-05, 1.6987087e-06, -2.5205726e-07, 6.4695736e-09),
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

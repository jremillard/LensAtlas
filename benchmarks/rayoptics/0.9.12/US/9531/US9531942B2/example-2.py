"""US9531942B2/example-2: camera lens, 11 elements, 56.64 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 56.64 / 1.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (103.83, 2.92, (1.48749, 70.2)),  # 1
    (283.14, 0.15, None),
    (32.69, 8.96, (1.497, 81.6)),
    (185.2, 0.15, None),
    (32.05, 4.63, (1.497, 81.6)),  # 5
    (58.77, 0.15, None),
    (28.79, 3.62, (1.883, 40.8)),
    (44.73, 1.31, (1.75211, 25.1)),
    (28.87, 2.93, None),
    (91.92, 1.3, (1.673, 38.2)),  # 10
    (16.39, 6.87, None),
    (0.0, 11.73, None),  # 12: stop
    (-83.99, 1.5, (1.58313, 59.4)),
    (111.2, 0.39, None),
    (-193.97, 6.56, (2.001, 29.1)),  # 15
    (-14.5, 1.19, (1.8081, 22.8)),
    (30.28, 6.93, (2.001, 29.1)),
    (-48.15, 0.9, None),
    (293.18, 1.77, (1.48749, 70.2)),
    (-293.18, 10.0, None),  # 20
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 5.500844, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    13: (-1.0, 4.2425135e-04, -6.3565111e-04, 1.5141534e-04, -1.4455559e-05, -4.3619452e-06, 1.1549048e-06, -8.1599752e-09, -2.0798418e-08, 1.889692e-09, -7.7225202e-11, -3.5276438e-12, 5.6690626e-12, -7.1519469e-13, -3.4765359e-14, 9.4964095e-15, -1.8369344e-16, -3.5656607e-17, 1.5813241e-18),
    14: (-1.0, 3.5009218e-04, -5.129442e-04, 1.1350612e-04, -1.0258738e-05, -3.6767854e-06, 1.2407439e-06, -8.9824466e-08, -1.9805153e-08, 4.6428446e-09, -2.0450947e-10, -4.8041079e-11, 6.9487352e-12, -5.5601733e-14, -5.2312392e-14, 3.3641782e-15, 6.5265536e-17, -1.2833826e-17, 3.4385836e-19),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))

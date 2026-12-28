"""US12443007B2/example-2: wide-angle lens, 11 elements, 7.216 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 7.216 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.49041, 1.0, (1.883, 39.22)),  # 1
    (14.54722, 2.0, None),
    (36.50742, 1.945, (1.58313, 59.38)),
    (10.52919, 5.235, None),
    (73.85866, 1.134, (1.497, 81.61)),  # 5
    (9.21745, 6.143, None),
    (-122.2347, 2.0, (1.68948, 31.02)),
    (-24.05731, 1.576, None),
    (195.80335, 5.222, (1.51742, 52.43)),
    (40.62545, 3.386, (1.48749, 70.44)),  # 10
    (-13.89337, 2.349, None),
    (0.0, 6.502, None),  # 12: stop
    (42.71303, 1.0, (1.883, 39.22)),
    (10.75653, 2.258, (1.66382, 27.35)),
    (29.2968, 0.1, None),  # 15
    (15.64951, 5.042, (1.4971, 81.56)),
    (-19.77003, 0.1, None),
    (26.02045, 1.0, (1.92119, 23.96)),
    (10.03141, 6.914, (1.497, 81.61)),
    (-29.63771, 9.6, None),  # 20
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.959, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    3: (0.0, 3.4999385e-04, -1.6332783e-05, -1.6293508e-06, 4.0132127e-08, 9.9620257e-09, -4.4870263e-11, -3.7960007e-11, 9.1164279e-13, 4.7878588e-14),
    4: (0.0, 2.112037e-04, -3.8399732e-06, -2.8835012e-06, 2.0985657e-07, -4.4572765e-08, -5.8327904e-10, 4.5506265e-10, 7.6928615e-12, -1.5083997e-12),
    7: (0.0, -2.4268811e-04, 0.0, 1.5804157e-06, 0.0, 1.4223401e-08, 0.0, -5.2479914e-12, 0.0, 0.0),
    8: (0.0, -1.3781249e-04, 0.0, 1.2978156e-06, 0.0, 4.0911732e-09, 0.0, 9.4452392e-12, 0.0, 0.0),
    16: (0.0, 2.4906463e-05, 0.0, -2.7274631e-07, 0.0, -4.7723308e-10, 0.0, -2.8411922e-11, 0.0, 0.0),
    17: (0.0, 1.1732583e-04, 0.0, -5.0927337e-07, 0.0, 4.1065031e-09, 0.0, -8.5318413e-11, 0.0, 0.0),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))

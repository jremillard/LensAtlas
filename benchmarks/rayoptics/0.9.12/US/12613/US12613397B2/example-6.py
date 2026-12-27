"""US12613397B2/example-6: camera lens, 13 elements, 56.67 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 56.67 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3395.1569, 2.1, (1.51742, 52.15)),  # 1
    (58.1682, 6.4667, None),
    (74.0322, 3.5505, (1.77535, 50.3)),
    (153.3942, 15.42, None),
    (42.4814, 4.2313, (2.00069, 25.46)),  # 5
    (130.7358, 4.3112, None),
    (33.8928, 5.3234, (1.497, 81.61)),
    (848.1439, 1.5, (1.84666, 23.84)),
    (30.8686, 5.6532, None),
    (0.0, 3.2952, None),  # 10: stop
    (-1998.5918, 2.3248, (1.80225, 45.45)),
    (-34995.5964, 0.3024, None),
    (-142.3892, 1.5, (1.5927, 35.45)),
    (24.1595, 10.2742, (1.55032, 75.5)),
    (-27.6669, 0.6305, None),  # 15
    (-28.049, 1.52, (1.77047, 29.74)),
    (42.2219, 7.4809, (1.902, 25.26)),
    (-41.4373, 1.5, None),
    (54.6186, 12.3453, (1.8485, 43.79)),
    (-49.7007, 1.52, (1.59551, 39.22)),  # 20
    (37.3059, 7.9438, None),
    (-76.8164, 2.5455, (1.68948, 31.02)),
    (-1406.3294, 17.3369, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.0569, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.0370108e-05, -2.2837244e-08, 1.5881928e-10, -2.7238168e-13),
    12: (0.0, -1.4890456e-05, -1.4092898e-08, 1.4530204e-10, -2.5033093e-13),
    22: (0.0, -2.5350781e-05, 5.0780164e-08, -5.4993528e-11, 4.3033371e-14),
    23: (0.0, -2.0566239e-05, 5.3699159e-08, -5.6857976e-11, 4.1725261e-14),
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))

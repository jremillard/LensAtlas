"""US10739557B2/example-3: camera lens, 10 elements, 16.508 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 16.508 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.01378, 1.999, (1.804, 46.58)),  # 1
    (19.63889, 6.517, None),
    (36.66391, 3.914, (1.90366, 31.34)),
    (164.79785, 4.452, None),
    (41.71019, 1.199, (1.497, 81.61)),  # 5
    (10.0754, 12.149, None),
    (20.05162, 4.439, (1.741, 52.64)),
    (-15.65457, 1.176, (1.84666, 23.78)),
    (-24.08319, 1.504, None),
    (0.0, 3.084, None),  # 10: stop
    (-13.30426, 0.897, (1.6727, 32.1)),
    (20.50802, 4.031, (1.80139, 45.45)),
    (-13.02611, 2.79, None),
    (-7.97787, 1.546, (1.6935, 53.2)),
    (-10.93142, 5.594, None),  # 15
    (-14.63041, 1.451, (1.94595, 17.98)),
    (-19.20114, 0.149, None),
    (88.0, 2.92, (1.91082, 35.25)),
    (-88.0, 5.0, None),
    (0.0, 2.8, (1.5168, 64.2)),  # 20
    (0.0, 2.632, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    13: (-1.0, -3.4905723e-04, 4.8059813e-04, -2.9872044e-04, 1.0761867e-04, -5.9274075e-06, -9.3636659e-06, 2.5929584e-06, 1.5846999e-07, -1.5273453e-07, 1.0113606e-08, 3.6770685e-09, -3.9153331e-10, -6.8912172e-11, 1.013098e-11, 4.2949688e-13, -9.0990962e-14, -1.8025717e-15, 3.9493243e-16),
    14: (-1.0, -9.9904822e-06, 8.6604579e-04, 8.4755805e-05, -1.0025971e-04, 3.9653127e-05, -4.205285e-06, -1.6042886e-06, 5.1165866e-07, -1.6995265e-08, -1.3538768e-08, 1.8635636e-09, 1.042806e-10, -3.7906349e-11, 1.0555601e-12, 3.1552119e-13, -2.0138868e-14, -9.7986284e-16, 8.5861779e-17),
    15: (-1.0, 7.2942655e-04, -1.6081357e-04, 5.3756316e-04, -1.5086178e-04, -4.8018892e-06, 1.3264134e-05, -2.1579041e-06, -3.155945e-07, 1.1338241e-07, -1.2587904e-09, -2.3580736e-09, 1.4144475e-10, 2.6975308e-11, -2.5065441e-12, -1.3929119e-13, 1.6952879e-14, 3.0860955e-16, -4.5333491e-17),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))

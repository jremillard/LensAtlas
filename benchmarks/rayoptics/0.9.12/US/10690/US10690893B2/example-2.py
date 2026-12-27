"""US10690893B2/example-2: camera lens, 11 elements, 24.522 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 24.522 / 2.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-920.32691, 1.8, (1.48749, 70.24)),  # 1
    (14.56224, 6.553, None),
    (42.62653, 3.448, (1.69714, 56.64)),
    (-35.96338, 3.152, None),
    (-28.40561, 1.3, (1.59973, 38.03)),  # 5
    (22.70481, 1.0, None),
    (27.48814, 4.605, (1.79999, 48)),
    (-14.60566, 1.312, (1.55829, 44.07)),
    (65.92328, 8.012, None),
    (0.0, 2.5, None),  # 10: stop
    (30.65292, 2.506, (1.79999, 27.23)),
    (-111.24384, 2.638, None),
    (18.16352, 2.833, (1.56321, 43.15)),
    (11.37307, 3.5, None),
    (0.0, 4.636, (1.497, 81.61)),  # 15
    (-9.49637, 1.0, (1.86826, 21.59)),
    (-835.50956, 5.904, None),
    (-21.08084, 3.342, (1.89401, 38.6)),
    (-15.20987, 0.3, None),
    (64.62855, 4.658, (1.80348, 40.45)),  # 20
    (-45.02296, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 14.352, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A15
    20: (0.0, 3.3306691e-20, -1.3787514e-06, -6.0741244e-06, 7.2702382e-07, 7.2942088e-08, -1.9065327e-08, 7.887655e-12, 1.980351e-10, -6.0417744e-12, -9.5317863e-13, 4.2609183e-14, 1.8325306e-15, -9.2863835e-17),
    21: (0.0, 1.6653345e-20, -8.4134939e-07, -4.3751197e-06, 2.8685558e-07, 9.3256132e-08, -1.2754837e-08, -6.957484e-10, 1.6376365e-10, 4.0355928e-13, -9.0654578e-13, 1.695169e-14, 1.9460777e-15, -5.5618455e-17),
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))

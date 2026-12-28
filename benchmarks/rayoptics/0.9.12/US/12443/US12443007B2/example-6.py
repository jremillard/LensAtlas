"""US12443007B2/example-6: wide-angle lens, 10 elements, 10.304 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 10.304 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.72601, 1.0, (1.883, 39.22)),  # 1
    (13.15784, 4.358, None),
    (20.75317, 2.0, (1.5642, 60.41)),
    (10.83497, 3.712, None),
    (9.7955, 1.0, (1.584, 56.85)),  # 5
    (7.25403, 7.627, None),
    (-14.354, 1.0, (1.6891, 31.17)),
    (-18.46865, 1.5, None),
    (94.34955, 1.0, (1.8507, 26.91)),
    (-33.62005, 0.977, None),  # 10
    (0.0, 9.14, None),  # 11: stop
    (21.80773, 2.0, (1.8349, 42.69)),
    (10.92491, 3.324, (1.68376, 37.64)),
    (21.79785, 0.1, None),
    (16.0649, 4.178, (1.48563, 85.19)),  # 15
    (-21.18043, 0.1, None),
    (38.47294, 3.604, (1.963, 24.11)),
    (11.07592, 5.521, (1.52841, 76.45)),
    (-33.21732, 16.148, None),
    (0.0, 2.85, (1.5168, 64.2)),  # 20
    (0.0, 1.105, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    3: (0.0, 4.0008505e-04, -1.9291343e-05, -1.3418718e-06, 8.1295202e-08, 7.9751103e-09, -5.2044019e-11, -4.2237172e-11, 3.1138299e-13, 7.1974291e-14),
    4: (0.0, 3.7846833e-04, -6.140327e-06, -4.1612768e-06, 2.3115545e-07, -1.6254452e-08, 1.0451228e-09, 1.180296e-10, -1.5826384e-11, -5.5780145e-13),
    7: (0.0, -1.5588516e-05, 0.0, -4.4303415e-07, 0.0, -1.4509873e-08, 0.0, -9.3879825e-10, 0.0, 0.0),
    8: (0.0, -5.5755903e-05, 0.0, -2.0708562e-07, 0.0, -4.1970916e-08, 0.0, -2.5018576e-10, 0.0, 0.0),
    15: (0.0, -5.7918958e-06, 0.0, -3.2772965e-09, 0.0, 8.2732195e-11, 0.0, -2.1084905e-11, 0.0, 0.0),
    16: (0.0, 8.1280485e-05, 0.0, -6.4729384e-08, 0.0, 1.5206699e-09, 0.0, -4.6742172e-11, 0.0, 0.0),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))

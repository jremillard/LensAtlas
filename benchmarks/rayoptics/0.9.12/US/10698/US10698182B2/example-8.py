"""US10698182B2/example-8: camera lens, 10 elements, 17.643 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 17.643 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.75472, 1.0, (1.66045, 61.04)),  # 1
    (11.49413, 4.78, None),
    (48.60231, 1.8, (1.5168, 64.2)),
    (24.94617, 3.1, None),
    (-250.05626, 1.51, (1.61789, 33.79)),  # 5
    (12.6178, 4.0, (1.883, 39.22)),
    (-39.45585, 4.1, None),
    (0.0, 5.4, None),  # 8: stop
    (-18.94761, 2.385, (1.84887, 40.12)),
    (-17.07701, 0.299, None),  # 10
    (0.0, 3.719, (1.76797, 51.2)),
    (-13.34343, 0.78, (1.68661, 30.96)),
    (207.84852, 4.197, (1.83481, 42.74)),
    (-14.20708, 2.0, None),
    (-19.37055, 0.54, (1.69895, 30.13)),  # 15
    (21.32206, 6.193, None),
    (43.34796, 7.0, (1.5168, 64.2)),
    (-25.29351, 10.997, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.003, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 1.0899781e-03, -1.1601299e-03, 5.7891615e-04, -1.3169746e-04, -6.5020957e-07, 6.2744704e-06, -8.3613733e-07, -9.3154238e-08, 2.6899297e-08, -1.8691629e-10, -3.5461471e-10, 1.7380701e-11, 2.1322335e-12, -1.5579344e-13, -4.7119918e-15, 4.3339024e-16, 0.0, 0.0),
    4: (0.0, 4.2149505e-19, -2.118212e-04, 2.1444745e-04, -8.2732757e-05, 7.6242828e-06, 3.4310339e-06, -8.4568197e-07, -2.5905853e-08, 2.4594626e-08, -1.0866469e-09, -3.2952405e-10, 2.6499804e-11, 2.0638111e-12, -2.2110109e-13, -4.6992785e-15, 6.4115039e-16, 0.0, 0.0),
    9: (0.0, 2.5097885e-05, -6.5961159e-05, -4.9731256e-05, 3.3966323e-05, -3.7526359e-06, -2.6205682e-06, 6.6596069e-07, 1.0781955e-07, -4.8717592e-08, -8.5452712e-10, 1.9054152e-09, -9.3298676e-11, -3.9897542e-11, 2.4632314e-12, 4.9122455e-13, 5.1773981e-14, -2.3771754e-14, 1.5623062e-15),
    10: (0.0, 3.5069803e-04, -1.5345587e-04, 9.5793978e-06, 3.9655057e-05, -1.0122189e-05, -2.5925373e-06, 1.2399406e-06, 5.5757464e-08, -7.5909048e-08, 2.8102038e-09, 2.6373576e-09, -2.109967e-10, -5.2962674e-11, 5.6190469e-12, 5.6554107e-13, -6.8327638e-14, -2.646429e-15, 3.3112372e-16),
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
print(json.dumps(out))

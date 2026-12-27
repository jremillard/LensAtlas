"""US10996445B2/example-2: camera lens, 11 elements, 30.92 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 30.92 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.21544, 2.4, (1.95906, 17.47)),  # 1
    (22.48267, 6.08, None),
    (68.12574, 2.4, (1.43875, 94.66)),
    (23.61816, 2.5, None),
    (30.54618, 4.38, (1.51633, 64.06)),  # 5
    (26.32893, 6.8, None),
    (53.39407, 6.75, (2.00272, 19.32)),
    (601.46536, 3.98, None),
    (-61.43212, 3.16, (1.51601, 52)),
    (31.70612, 5.4, (1.84986, 43.01)),  # 10
    (-53.51531, 4.74, None),
    (0.0, 9.3, None),  # 12: stop
    (-21.51854, 2.4, (1.78208, 31.34)),
    (40.16636, 6.01, (1.6294, 60.02)),
    (-26.48334, 0.3, None),  # 15
    (52.0399, 8.5, (1.656, 58.7)),
    (-31.43384, 1.89, None),
    (-171.32717, 3.03, (1.88105, 39.9)),
    (28.05098, 8.91, (1.53775, 74.7)),
    (-124.02658, 37.098, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    5: (0.0, 1.9014797e-05, -5.9421072e-07, 4.9684173e-08, 2.5214329e-10, -1.1686112e-10, -5.5848781e-12, 2.911829e-13, 2.16507e-14, 7.066404e-16, 4.8286888e-17, -1.7384363e-18, -5.9889227e-19, 2.200979e-20, -6.2820794e-22, -1.5722003e-23, 2.6111362e-25, 1.469312e-25),
    6: (0.0, 7.6176496e-06, 9.8018206e-07, -9.7914281e-08, 2.4319357e-09, 5.9389584e-11, -8.1924273e-13, -1.2178521e-13, -1.1220021e-14, 1.016524e-15, 7.1409136e-17, 7.7942779e-18, -1.4749388e-19, -2.5113238e-20, -1.1579122e-21, -1.5212148e-22, -6.1989434e-24, 1.2174183e-24),
    16: (0.0, -2.6466641e-06, -8.0409416e-08, -8.537192e-09, 3.6787058e-09, -1.7231605e-10, -7.9807095e-12, 9.9131597e-13, 5.6321148e-15, -1.1800992e-15, -7.2313883e-17, -3.2478263e-18, -5.96333e-21, 4.192699e-20, -1.5866729e-22, -3.1350111e-23, -4.1067009e-24, 1.8187812e-25),
    17: (0.0, 1.3551722e-05, -1.4015593e-06, 1.8724574e-07, -9.3290472e-09, -3.4673335e-10, 6.0143505e-11, -1.1889684e-12, -8.5436952e-14, 2.9485627e-15, -5.678055e-17, 9.1786546e-18, -9.0264248e-22, -1.3637548e-20, -7.5905868e-22, 1.9868023e-23, -2.6633728e-24, 2.5235835e-25),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

"""US9383553B2/example-5: miniature camera lens, 7 elements, 6.544 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.544 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.55154, 1.042, (1.6893, 53.08)),  # 1
    (10.63988, 0.15, None),
    (10.28711, 0.55, (1.99754, 20.51)),
    (7.09317, 0.226, None),
    (0.0, 0.261, None),  # 5: stop
    (61.89348, 0.702, (1.54492, 55.89)),
    (-28.00523, 0.302, None),
    (-26.55328, 0.503, (1.63351, 23.63)),
    (-684.12145, 0.657, None),
    (25.36826, 1.351, (1.54492, 55.89)),  # 10
    (-3.74501, 0.15, None),
    (11.10144, 0.5, (1.63351, 23.63)),
    (12.17088, 0.481, None),
    (18.31268, 0.507, (1.54492, 55.89)),
    (2.07673, 0.612, None),  # 15
    (0.0, 0.25, (1.51633, 64.14)),
    (0.0, 0.434, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-5.8929545, -1.9779288e-03, 2.7754944e-02, -2.5320873e-02, 3.6041594e-02, -3.5172178e-02, 2.02717e-02, -6.2486735e-03, 8.2335933e-04),
    2: (13.220235, 4.198921e-03, -3.9079017e-02, 5.7159667e-02, -7.8280277e-02, 8.3873762e-02, -5.2038611e-02, 1.6742647e-02, -2.1996115e-03),
    3: (-9.0059411, 1.2475174e-03, -3.3581149e-02, 2.4688471e-02, -4.5835441e-02, 7.6973339e-02, -5.9710465e-02, 2.161012e-02, -2.9923859e-03),
    4: (-1.30609018, 1.6483011e-02, -9.7790208e-02, 1.9197315e-01, -2.881487e-01, 2.8063765e-01, -1.5976969e-01, 4.7570948e-02, -5.4600068e-03),
    6: (49.000009, 2.2238869e-03, -3.6465297e-02, 3.4922827e-02, -4.4531226e-02, 2.9196084e-02, -9.2599842e-03, 1.3459887e-03, -2.369684e-04),
    7: (-47.758247, -2.3583787e-02, 7.448346e-02, -2.9002359e-01, 4.6538843e-01, -4.5011094e-01, 2.5536899e-01, -7.8352272e-02, 9.9176061e-03),
    8: (43.566282, -7.3040338e-03, -3.8645051e-02, -3.7699498e-02, 4.8514479e-02, -2.7943934e-02, 4.2950971e-03, 1.1946306e-03, 1.2382229e-04),
    9: (-50.987306, -1.0377317e-02, -1.2085943e-02, -5.9252811e-02, 7.8005469e-02, -5.7820137e-02, 2.5770135e-02, -6.2776586e-03, 7.8272755e-04),
    10: (41.012915, 5.7735437e-03, -2.0884749e-02, 1.9020572e-02, -1.102935e-02, 2.3061e-03, -8.0750687e-04, 4.1418904e-04, -7.8887098e-05),
    11: (0.0, -4.1737169e-02, 2.3117361e-02, 1.0047878e-02, -3.7170456e-03, -2.168298e-03, 4.320532e-04, 1.5596265e-04, -2.7975659e-05),
    12: (0.0, -4.3477431e-02, 2.3879775e-03, 3.6120356e-03, -4.4853463e-04, -2.2383952e-03, 4.2997356e-04, 1.228139e-04, -2.390518e-05),
    13: (-17.480154, -9.4032043e-03, 3.902055e-04, -5.6578683e-03, -1.2826969e-04, 6.6355671e-04, -8.4009368e-05, -1.2694089e-05, 2.7958786e-06),
    14: (-0.76605926, -7.6385764e-04, -1.0452077e-01, 5.169545e-02, -3.9495533e-03, -2.9509401e-03, 8.7795355e-04, -9.1739962e-05, 3.1211266e-06),
    15: (-6.1235601, -3.5026411e-03, -5.6434532e-02, 3.4059063e-02, -6.3580544e-03, -8.1588132e-04, 5.3352732e-04, -8.5563671e-05, 4.9363007e-06),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))

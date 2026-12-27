"""US9817214B2/embodiment-4: miniature camera lens, 6 elements, 4.44 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.44 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (2.132, 0.403, (1.544, 56)),
    (3.237, 0.061, None),
    (2.748, 0.501, (1.544, 56)),
    (-9.557, 0.05, None),  # 5
    (7.282, 0.276, (1.651, 22)),
    (2.452, 0.342, None),
    (-9.725, 0.459, (1.544, 56)),
    (-5.672, 0.623, None),
    (-136.311, 0.793, (1.651, 22)),  # 10
    (62.712, 0.054, None),
    (1.863, 0.6, (1.535, 56)),
    (1.302, 0.307, None),
    (0.0, 0.11, (1.514, 55)),
    (0.0, 0.712, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7561, -2.5965e-02, 7.6214e-03, -8.6332e-02, 1.2652e-01, -1.246e-01, 7.4868e-02, -1.8808e-02),
    3: (-11.966, -1.0601e-01, 4.1048e-02, -8.6272e-02, 2.73e-01, -3.7234e-01, 2.4507e-01, -6.45e-02),
    4: (-2.2897, -8.6416e-02, 9.5445e-02, -1.4882e-01, 4.3732e-01, -6.1418e-01, 4.1366e-01, -1.1269e-01),
    5: (-200.0, -1.07e-01, 4.0574e-01, -9.4855e-01, 1.3446e+00, -1.2325e+00, 6.7555e-01, -1.6693e-01),
    6: (47.412, -1.5224e-01, 4.9337e-01, -1.1061e+00, 1.5501e+00, -1.4563e+00, 8.5575e-01, -2.3765e-01),
    7: (-14.954, 3.3942e-02, 8.1864e-02, -1.0584e-01, 3.5465e-02, 7.6756e-02, -7.5862e-02, 2.5827e-02),
    8: (75.455, -8.1911e-02, -2.4879e-02, 1.5406e-01, -2.1252e-01, 1.5626e-01, -4.0016e-02, -1.9868e-03),
    9: (19.199, -6.2204e-02, -3.873e-02, 1.183e-01, -1.2009e-01, 8.4275e-02, -3.0834e-02, 5.0677e-03),
    10: (-200.0, 2.6601e-02, -1.014e-01, 6.144e-02, -2.3132e-02, 4.7681e-03, -4.6534e-04, 1.415e-05),
    11: (200.0, -3.5366e-04, -2.1499e-02, 1.7984e-03, 2.3989e-03, -1.0505e-03, 1.9187e-04, -1.3739e-05),
    12: (-7.0358, -1.5721e-01, 7.0629e-02, -2.8309e-02, 7.7617e-03, -1.2033e-03, 9.6151e-05, -3.16e-06),
    13: (-5.0544, -8.008e-02, 2.9463e-02, -8.4303e-03, 1.6734e-03, -2.1695e-04, 1.5979e-05, -4.9541e-07),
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
print(json.dumps(out))

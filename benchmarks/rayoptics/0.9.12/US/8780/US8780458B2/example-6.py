"""US8780458B2/example-6: miniature camera lens, 5 elements, 3.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.677, 0.51, (1.5447, 56.2)),  # 1
    (23.575, 0.07, None),
    (0.0, 0.0, None),  # 3: stop
    (1.877, 0.1, (1.632, 23.4)),
    (1.236, 0.8, None),  # 5
    (31.525, 0.26, (1.632, 23.4)),
    (4.618, 0.15, None),
    (-14.053, 0.66, (1.7725, 49.6)),
    (-2.169, 1.3, None),
    (2.699, 0.39, (1.5447, 56.2)),  # 10
    (1.208, 0.5, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.11076, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A40
    1: (1.3752, -1.7889e-02, -1.5015e-02, 6.7335e-03, -1.1688e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-50.0, 5.4575e-02, 1.1811e-02, -4.224e-02, 4.9923e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-15.073, -8.4037e-03, 5.4088e-02, -7.445e-02, -2.6884e-02, 3.3683e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.8347, 2.9425e-02, 1.0431e-01, -1.1814e-01, 5.6857e-03, 4.6326e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-15.382, -1.6205e-01, 4.7001e-02, -3.1089e-02, -3.4682e-04, 8.2125e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-49.711, -1.0081e-01, 2.319e-02, -7.8746e-03, -1.6069e-03, 1.9213e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (43.453, -3.4816e-02, 1.3118e-02, 5.2479e-03, -1.2206e-03, -5.657e-05, -3.3612e-06, -8.2505e-07, 1.5746e-07, 1.6404e-07, 6.0583e-08, 1.5322e-08, 1.6557e-09, -1.29e-09, -6.101e-10, -2.125e-10, -9.8958e-11, 4.7061e-11, 5.6875e-12, 3.08e-14),
    9: (-7.0732, -1.0283e-01, 5.4947e-02, -3.1765e-02, 1.7008e-02, -3.3673e-03, -2.3836e-05, 4.6714e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-26.867, -1.8157e-01, 6.4804e-02, -9.8283e-03, -1.2382e-05, 1.608e-04, -1.1765e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.0753, -8.6272e-02, 3.0916e-02, -7.7747e-03, 1.2637e-03, -1.2582e-04, 5.645e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

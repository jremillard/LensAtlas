"""US8427759B2/example-5: miniature camera lens, 3 elements, 3.628 mm, f/3.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.628 / 3.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (0.822, 0.5, (1.5247, 56.2)),
    (1.689, 0.371, None),
    (-3.009, 0.3, (1.6142, 26)),
    (15.42, 0.7326, None),  # 5
    (1.62, 0.6, (1.6142, 26)),
    (1.38, 0.35, None),
    (0.0, 0.3, (1.51633, 64.2)),
    (0.0, 0.439, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.9364151, -1.986518e-01, 1.380496e-01, -4.78748e-01, -7.87217e+00, 0.0, 0.0, 0.0),
    3: (-3.087456, 4.160485e-01, -6.131399e-02, 6.229271e+00, -1.425891e+01, 5.609518e+01, 0.0, 0.0),
    4: (22.22221, -6.004975e-01, 2.685851e+00, -1.048226e+01, 2.188325e+01, -1.370214e+01, 0.0, 0.0),
    5: (0.0, -7.592701e-01, 3.334627e+00, -9.723934e+00, 1.684345e+01, -1.501855e+01, 5.845048e+00, 0.0),
    6: (-10.35886, -1.046718e-01, -3.007844e-01, 2.495829e-01, 1.103298e-01, -1.185574e-01, -1.270811e-01, 9.251858e-02),
    7: (-0.118299, -4.108258e-01, 7.541289e-02, -4.932627e-03, 5.622894e-03, -1.129859e-02, 3.010675e-03, -4.223644e-04),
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

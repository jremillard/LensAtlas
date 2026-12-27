"""USRE47270E/example-1: miniature camera lens, 5 elements, 3.75 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.75 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.494, 0.554, (1.5346, 56)),  # 1: stop
    (15.307, 0.055, None),
    (4.867, 0.295, (1.6354, 23.9)),
    (2.081, 0.395, None),
    (199.951, 0.443, (1.5346, 56)),  # 5
    (-13.687, 0.479, None),
    (-5.445, 0.352, (1.5346, 56)),
    (-5.735, 0.05, None),
    (1.429, 0.69, (1.5346, 56)),
    (1.179, 0.23, None),  # 10
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.671, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.232e-03, -4.156e-02, 1.146e-01, -1.02e-01, 0.0, 0.0, 0.0),
    2: (0.0, -2.852e-01, 7.759e-01, -9.391e-01, 3.755e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.709e-01, 1.044e+00, -1.322e+00, 6.076e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.733e-01, 5.688e-01, -7.018e-01, 3.827e-01, 0.0, 0.0, 0.0),
    5: (0.0, -2.063e-01, 1.702e-01, -1.919e-01, 1.962e-01, -3.889e-02, -7.757e-02, 7.712e-02),
    6: (0.0, -1.502e-01, 7.633e-02, -2.745e-01, 4.997e-01, -4.127e-01, 1.599e-01, -1.374e-02),
    7: (0.0, 3.64e-01, -4.621e-01, 3.053e-01, -1.135e-01, -4.504e-03, 1.468e-02, -2.511e-03),
    8: (0.0, 7.839e-02, 3.33e-02, -7.131e-02, 3.114e-02, -7.637e-03, 1.613e-03, -2.096e-04),
    9: (-1.189, -4.505e-01, 2.283e-01, -5.421e-02, 2.224e-03, 1.448e-03, -1.66e-04, -1.344e-05),
    10: (-2.993, -2.108e-01, 1.146e-01, -4.59e-02, 1.134e-02, -1.666e-03, 1.401e-04, -6.057e-06),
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

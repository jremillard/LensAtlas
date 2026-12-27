"""US9753258B2/example-8: miniature camera lens, 6 elements, 6.69 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.69 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.705, None),  # 1: stop
    (3.172, 0.96, (1.544, 55.57)),
    (99.0, 0.15, None),
    (3.826, 0.311, (1.635, 23.97)),
    (2.399, 0.673, None),  # 5
    (11.979, 0.919, (1.535, 55.66)),
    (-32.041, 0.05, None),
    (-25.29, 0.718, (1.614, 25.58)),
    (27.962, 0.472, None),
    (-13.331, 0.728, (1.535, 55.66)),  # 10
    (-2.924, 0.03, None),
    (0.0, 1.2, (1.535, 55.66)),
    (0.0, 0.588, None),
    (-99.0, 0.664, (1.535, 55.66)),
    (2.965, 0.34, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.696, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.433e-03, -6.158e-04, 2.641e-04, -1.513e-05, 0.0, 0.0, 0.0),
    3: (0.0, 1.677e-03, 1.392e-03, -2.509e-04, 5.799e-07, 0.0, 0.0, 0.0),
    4: (0.0, -3.749e-02, 1.283e-02, -2.525e-03, 1.587e-04, 0.0, 0.0, 0.0),
    5: (0.0, -4.502e-02, 1.368e-02, -2.961e-03, 2.885e-04, -3.652e-06, 0.0, 0.0),
    6: (0.0, -2.79e-03, -1.851e-03, 2.349e-04, -8.988e-05, 0.0, 0.0, 0.0),
    7: (0.0, -5.335e-03, -2.975e-03, 4.844e-05, -1.22e-05, 0.0, 0.0, 0.0),
    8: (0.0, -1.572e-02, 1.064e-04, 2.704e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.262e-02, 2.755e-05, 1.779e-04, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -3.529e-03, 2.704e-03, -9.42e-04, 7.961e-05, 0.0, 0.0, 0.0),
    11: (-2.13, 4.523e-03, 1.639e-03, -5.554e-04, 4.238e-05, 0.0, 0.0, 0.0),
    12: (0.0, 7.035e-03, -8.002e-04, -9.971e-04, 3.042e-04, -4.121e-05, 2.055e-06, 0.0),
    13: (0.0, 1.021e-02, -4.684e-03, 8.945e-04, -1.131e-04, 8.819e-06, -3.843e-07, 7.255e-09),
    14: (0.0, -2.533e-02, 1.013e-03, 3.874e-04, -5.226e-05, 2.669e-06, -5.735e-08, 3.54e-10),
    15: (-6.123, -1.954e-02, 2.462e-03, -2.256e-04, 1.384e-05, -4.734e-07, 6.592e-09, 0.0),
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

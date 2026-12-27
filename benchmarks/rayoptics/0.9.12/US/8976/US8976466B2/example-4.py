"""US8976466B2/example-4: miniature camera lens, 5 elements, 4.88 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.88 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (2.741, 0.52, (1.53463, 56.22)),
    (-14.448, 0.2, None),
    (4.952, 0.3, (1.61417, 25.64)),
    (1.812, 0.25, None),  # 5
    (4.282, 0.59, (1.53463, 56.22)),
    (500.0, 0.84, None),
    (-2.262, 0.7, (1.53463, 56.22)),
    (-1.153, 0.37, None),
    (5.007, 0.61, (1.53463, 56.22)),  # 10
    (1.32, 0.75, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.279, -1.79037e-03, -8.03611e-04, 1.0241e-03, 0.0, 0.0, 0.0),
    3: (-6.609, -1.57927e-02, 5.05025e-02, -4.07441e-02, 1.26222e-02, 0.0, 0.0),
    4: (-64.772, -6.44405e-02, 1.49442e-01, -1.18136e-01, 3.30511e-02, 0.0, 0.0),
    5: (-8.807, -5.75049e-03, 7.65993e-02, -5.89296e-02, 1.36525e-02, 0.0, 0.0),
    6: (-44.123, 3.34671e-02, -4.13955e-02, 3.10495e-02, -5.8184e-03, -6.08447e-04, 0.0),
    7: (-531.932, 5.34756e-03, 2.51172e-03, -1.41412e-02, 6.90857e-03, -3.90127e-04, 0.0),
    8: (-0.22, -1.30213e-02, 2.01165e-02, -3.29704e-03, -2.85694e-04, -3.91144e-04, 8.96023e-05),
    9: (-1.592, 1.24602e-03, -1.09644e-02, 7.49208e-03, -1.9325e-04, -2.67655e-04, 1.30913e-05),
    10: (-103.807, -2.01088e-02, 1.88936e-03, 2.03766e-04, -3.98138e-05, 2.017e-06, -2.88183e-08),
    11: (-5.909, -2.77692e-02, 4.79349e-03, -6.73609e-04, 5.54594e-05, -2.17374e-06, 2.81129e-08),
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

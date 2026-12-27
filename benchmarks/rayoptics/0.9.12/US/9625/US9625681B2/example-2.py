"""US9625681B2/example-2: miniature camera lens, 5 elements, 4.201 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.201 / 2.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.329, None),  # 1: stop
    (1.34266, 0.387, (1.544, 55.9)),
    (-8.58169, 0.088, None),
    (-30.61767, 0.2, (1.634, 23.8)),
    (2.21569, 0.529, None),  # 5
    (-9.09332, 0.336, (1.634, 23.8)),
    (-7.45786, 0.67, None),
    (-3.34064, 0.261, (1.544, 55.9)),
    (-0.98453, 0.329, None),
    (-2.00189, 0.2, (1.544, 55.9)),  # 10
    (2.28571, 1.1, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.000957, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.206327, 2.1932444e-01, -6.7907471e-02, 8.0873815e-03, 1.7879906e-03, 1.2116206e-01, -5.5284165e-02),
    3: (-267.03771, 1.9791771e-02, 2.5346572e-02, -3.1585726e-02, 8.4304957e-02, -8.3308008e-02, 1.352432e-02),
    4: (711.18117, 2.3293449e-03, 1.0228139e-01, -1.143416e-03, -7.3992276e-02, -1.8389653e-01, 1.760007e-01),
    5: (5.3341257, -1.1235581e-01, 1.5555563e-01, -8.9059798e-02, -4.8008765e-02, -2.3416821e-01, 1.334857e-01),
    6: (28.169116, -1.7543339e-01, -2.413566e-02, 9.9442135e-02, 1.1970404e-01, 5.3907558e-02, -1.8640081e-01),
    7: (47.343181, -1.3331537e-01, -1.9567957e-02, 7.1112136e-02, 5.3381122e-02, 3.2545623e-02, -2.4581923e-02),
    8: (2.0188898, -4.4124136e-02, 3.7862002e-03, -4.3094909e-02, 3.1621065e-02, 4.941459e-04, -2.1385952e-03),
    9: (-3.531233, -1.611658e-02, 5.826241e-02, -2.8014422e-02, 5.6230378e-03, -2.4339938e-04, -3.7834991e-05),
    10: (-12.108612, 6.5497858e-03, -6.7496945e-03, 2.0874952e-03, -1.1854505e-04, -1.6565242e-05, 7.9929912e-07),
    11: (-30.122046, -6.1791574e-02, 1.1808867e-02, -2.8907327e-03, 2.7771414e-04, -7.709402e-06, 1.2209356e-06),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

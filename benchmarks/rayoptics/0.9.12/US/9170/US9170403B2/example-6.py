"""US9170403B2/example-6: miniature camera lens, 5 elements, 3.21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.39903, 0.369, (1.53391, 55.89)),  # 1
    (2.63154, 0.06, None),
    (0.0, 0.204, None),  # 3: stop
    (4.19278, 0.304, (1.63351, 23.63)),
    (2.28193, 0.078, None),  # 5
    (3.21358, 0.535, (1.53391, 55.89)),
    (-7.73601, 0.324, None),
    (16.9292, 0.516, (1.54488, 54.87)),
    (-2.06645, 0.297, None),
    (-4.75578, 0.587, (1.53391, 55.89)),  # 10
    (1.42605, 0.535, None),
    (0.0, 0.092, (1.51633, 64.14)),
    (0.0, 0.135, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-0.028937, 6.03787e-03, 1.42557e-02, -6.13109e-01, 2.67704e+00, -5.20194e+00, 4.36229e+00, -6.70385e-01, -7.59787e-01),
    2: (5.10745, 1.32515e-02, -1.65147e-01, 1.50165e-01, -5.70811e-01, 1.14517e+00, -1.4184e+00, 7.24098e-01, -2.21301e-01),
    4: (2.9025, 1.01177e-01, -1.31913e+00, 5.59261e+00, -1.66567e+01, 2.90027e+01, -2.84159e+01, 1.33878e+01, -1.8154e+00),
    5: (-18.7723, 1.33966e-01, -1.29417e+00, 5.31007e+00, -1.30819e+01, 1.91766e+01, -1.67309e+01, 8.08876e+00, -1.61224e+00),
    6: (-7.85439, -2.77972e-02, 2.93155e-02, -9.4883e-01, 3.9855e+00, -7.88187e+00, 8.2196e+00, -4.19196e+00, 7.76091e-01),
    7: (35.2037, -1.03544e-01, 6.79746e-01, -3.46999e+00, 8.29338e+00, -1.1487e+01, 9.21496e+00, -3.92526e+00, 6.85804e-01),
    8: (5.04397, 4.54294e-02, -3.80416e-01, 7.27469e-01, -1.46057e+00, 1.64737e+00, -9.96182e-01, 2.15621e-01, 1.92204e-02),
    9: (-5.14158, -1.86895e-03, -3.49088e-02, -3.0659e-01, 1.07308e+00, -1.82181e+00, 1.67182e+00, -7.37675e-01, 1.20452e-01),
    10: (-1.0295912, 6.06641e-02, -6.33096e-01, 5.44354e-01, -3.03943e-02, -1.39059e-01, 8.98514e-02, -2.87036e-02, 3.32668e-03),
    11: (-7.0, 6.36986e-02, -4.01231e-01, 4.42139e-01, -1.88135e-01, -3.27926e-03, 3.12722e-02, -1.04113e-02, 1.12645e-03),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

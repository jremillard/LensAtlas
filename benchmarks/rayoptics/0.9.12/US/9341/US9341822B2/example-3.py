"""US9341822B2/example-3: miniature camera lens, 6 elements, 5.57 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 5.57 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.411, 0.31, (1.5346, 56.1)),  # 1
    (2.411, 0.12, None),  # 2: stop
    (2.584, 0.786, (1.5346, 56.1)),
    (-3.786, 0.03, None),
    (13.454, 0.25, (1.6355, 24)),  # 5
    (2.712, 0.651, None),
    (-2.286, 0.619, (1.5346, 56.1)),
    (-1.734, 0.066, None),
    (2.736, 0.534, (1.6142, 26)),
    (2.425, 0.377, None),  # 10
    (-2.777, 0.49, (1.5346, 56.1)),
    (-10.661, 0.04, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.829, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.574e-02, -2.408e-03, -6.584e-02, 4.778e-02, -1.745e-04, -1.483e-02, 4.339e-03),
    2: (0.0, -8.011e-02, -9.318e-02, -1.939e-02, 2.819e-02, 5.15e-02, -5.701e-02, 1.391e-02),
    3: (0.0, 3.737e-02, -5.662e-02, 9.497e-04, 6.629e-03, 1.907e-02, -1.547e-02, -2.843e-03),
    4: (0.0, 3.028e-02, -4.81e-03, 1.48e-03, -1.931e-02, 4.487e-03, -1.826e-05, -4.979e-04),
    5: (0.0, -1.489e-01, 2.903e-02, 8.808e-04, 2.428e-03, 1.435e-02, -9.417e-03, 2.33e-03),
    6: (0.0, -1.486e-01, 3.921e-02, -3.126e-03, 3.864e-05, -4.673e-03, 8.094e-03, -2.132e-03),
    7: (0.0, 1.493e-01, -9.462e-02, 6.796e-02, -7.982e-02, 5.416e-02, -2.336e-02, 3.969e-03),
    8: (0.0, 7.146e-02, 2.321e-02, -3.123e-03, 2.538e-03, -5.186e-03, 1.796e-03, 2.765e-05),
    9: (0.0, -1.612e-01, 2.896e-02, 2.664e-03, -7.024e-03, 1.339e-03, 1.967e-04, -6.638e-05),
    10: (0.0, -1.729e-01, 4.397e-02, -1.147e-02, 1.109e-03, 2.599e-04, -6.764e-05, 2.959e-06),
    11: (0.0, -1.458e-02, 1.675e-02, -3.26e-03, 5.684e-04, -7.722e-05, 2.945e-06, 4.082e-07),
    12: (0.0, -2.949e-02, 2.146e-02, -5.72e-03, 5.604e-04, 1.266e-05, -5.799e-06, 2.795e-07),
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

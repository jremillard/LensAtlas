"""US9952406B2/table-1: miniature camera lens, 7 elements, 4.547 mm, f/2.355. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.547 / 2.355

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.95, 0.37, (1.544, 56.1)),  # 1: stop
    (2.711, 0.08, None),
    (2.478, 0.514, (1.544, 56.1)),
    (-7.494, 0.1, None),
    (-8.354, 0.24, (1.639, 23.2)),  # 5
    (4.731, 0.213, None),
    (4.292, 0.317, (1.639, 23.2)),
    (4.034, 0.121, None),
    (-35.733, 0.467, (1.544, 56.1)),
    (-3.222, 0.259, None),  # 10
    (-2.446, 0.352, (1.639, 23.2)),
    (-2.118, 0.401, None),
    (-9.809, 0.763, (1.534, 55.7)),
    (2.087, 0.154, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.6069, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.848, -2.4e-02, -2.1e-02, 6e-03, -2.2e-02, 9e-03),
    2: (0.0, -7.2e-02, -3.7e-02, 1.58e-01, -1.7e-01, 5.3e-02),
    3: (0.0, -2.7e-02, -2.4e-02, 1.83e-01, -1.52e-01, 4.1e-02),
    4: (-51.016, -1.8e-02, -8.3e-02, 2.06e-01, -1.47e-01, 3.6e-02),
    5: (-38.78, 3.5e-02, -9.7e-02, 2.22e-01, -1.98e-01, 6.4e-02),
    6: (17.336, -1.3e-02, 4.6e-02, -2.5e-02, 1.8e-02, -5e-03),
    7: (0.0, -1.8e-01, 1.51e-01, -1.63e-01, 1.31e-01, -4e-02),
    8: (-27.496, -1.43e-01, 1.3e-01, -1.19e-01, 7.7e-02, -1.7e-02),
    9: (0.0, -1.03e-01, 1.07e-01, -6.1e-02, 2.1e-02, -1e-03),
    10: (0.0, 0.0, 1.07e-01, -8.2e-02, 1.1e-02, -1e-03),
    11: (0.0, 1.23e-01, -1.36e-01, 5.7e-02, -2.2e-02, 4e-03),
    12: (-0.194, 1.21e-01, -9.9e-02, 3.8e-02, -1.1e-02, 2e-03),
    13: (-62.71, -1.36e-01, 2.4e-02, -2e-03, -2e-03, 0.0),
    14: (-10.695, -5.3e-02, 1.4e-02, -3e-03, 0.0, 0.0),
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
# From surface 14, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[13:-1])
)
print(json.dumps(out))

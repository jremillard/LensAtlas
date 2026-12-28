"""US9952406B2/table-3: miniature camera lens, 7 elements, 4.574 mm, f/2.355. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.574 / 2.355

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.95, 0.378, (1.544, 56.1)),  # 1: stop
    (3.284, 0.1, None),
    (2.921, 0.4, (1.544, 56.1)),
    (-8.375, 0.1, None),
    (-9.516, 0.22, (1.639, 23.2)),  # 5
    (4.647, 0.254, None),
    (4.611, 0.35, (1.639, 23.2)),
    (4.472, 0.141, None),
    (-38.36, 0.367, (1.544, 56.1)),
    (-3.349, 0.381, None),  # 10
    (-1.934, 0.311, (1.639, 23.2)),
    (-1.766, 0.272, None),
    (-13.212, 0.902, (1.534, 55.7)),
    (2.062, 0.176, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.605, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.02, -2.7e-02, -2.5e-02, 2e-03, -1.6e-02, 9e-03),
    2: (0.0, -8.1e-02, -3.5e-02, 1.58e-01, -1.61e-01, 5.1e-02),
    3: (0.0, -2.6e-02, -2.3e-02, 2.03e-01, -1.66e-01, 3.7e-02),
    4: (-30.147, 4e-03, -1.14e-01, 2.46e-01, -1.95e-01, 5.4e-02),
    5: (-38.78, 3.6e-02, -1e-01, 2.29e-01, -2.08e-01, 7.7e-02),
    6: (17.506, -2.4e-02, 1.07e-01, -1.3e-02, 1.6e-02, -4e-03),
    7: (0.0, -1.52e-01, 1.14e-01, -1.22e-01, -1.07e-01, -3.8e-02),
    8: (-24.728, -1.24e-01, 1.05e-01, -1.07e-01, 7.9e-02, -1.9e-02),
    9: (0.0, -8.1e-02, 7.4e-02, -6.4e-02, 3.5e-02, -5e-03),
    10: (0.0, -1.07e-01, -1.66e-01, -1.07e-01, 2.29e-01, 0.0),
    11: (0.0, 1.4e-01, -1.42e-01, 5.3e-02, -1.5e-02, 1e-03),
    12: (-0.226, 1.39e-01, -1.12e-01, 4.3e-02, -1.1e-02, 1e-03),
    13: (-62.71, -1.2e-01, 1.7e-02, -1e-03, -1e-03, 0.0),
    14: (-10.695, -4.2e-02, 1e-02, -2e-03, 0.0, 0.0),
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

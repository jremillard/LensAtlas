"""US9952406B2/table-7: miniature camera lens, 7 elements, 4.294 mm, f/2.295. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.294 / 2.295

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.957, 0.369, (1.544, 56.1)),  # 1: stop
    (3.273, 0.1, None),
    (2.922, 0.395, (1.544, 56.1)),
    (-9.89, 0.1, None),
    (-11.571, 0.24, (1.639, 23.2)),  # 5
    (4.736, 0.204, None),
    (3.225, 0.301, (1.544, 56.1)),
    (4.458, 0.292, None),
    (-6.636, 0.388, (1.544, 56.1)),
    (-2.827, 0.091, None),  # 10
    (-2.549, 0.402, (1.639, 23.2)),
    (-2.415, 0.255, None),
    (7.668, 0.824, (1.534, 55.7)),
    (1.542, 0.238, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.609, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.329, -2.8e-02, -2.9e-02, -5e-03, -2.4e-02, 1.4e-02),
    2: (0.0, -9.3e-02, -4.2e-02, 1.51e-01, -1.71e-01, 5.9e-02),
    3: (0.0, -3.5e-02, -1.3e-02, 1.96e-01, -1.5e-01, 2.8e-02),
    4: (-13.978, -1.7e-02, -9.7e-02, 2.31e-01, -1.6e-01, 3.2e-02),
    5: (-38.652, 2.4e-02, -1.1e-01, 2.06e-01, -1.76e-01, 6.6e-02),
    6: (18.037, -1.7e-02, 3.6e-02, -2e-02, 4e-03, 9e-03),
    7: (0.0, -1.47e-01, 9.9e-02, -6.8e-02, 5.4e-02, -2.3e-02),
    8: (-1.035, -1.18e-01, 5.5e-02, -4.1e-02, 4.6e-02, -1.5e-02),
    9: (5.877, -1.1e-01, 7.8e-02, -4.1e-02, 1.5e-02, 0.0),
    11: (0.0, 2.42e-01, -2.31e-01, 1.15e-01, -3.8e-02, 5e-03),
    13: (-6.71, -1.43e-01, 1.7e-02, 1e-03, -1e-03, 0.0),
    14: (-6.72, -5.6e-02, 1.4e-02, -3e-03, 0.0, 0.0),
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

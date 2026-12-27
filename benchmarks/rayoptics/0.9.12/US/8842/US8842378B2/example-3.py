"""US8842378B2/example-3: miniature camera lens, 4 elements, 4.645 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.645 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.663, 0.7331, (1.5247, 56.2)),
    (-6.029, 0.1748, None),
    (-1.767, 0.3141, (1.6142, 26)),
    (-4.369, 0.8962, None),  # 5
    (-1.636, 0.6362, (1.5847, 29)),
    (-1.925, 0.05, None),
    (1.3, 0.4724, (1.5247, 56.2)),
    (1.116, 0.7, None),
    (0.0, 0.3, (1.51633, 64.12)),  # 10
    (0.0, 1.0047, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.3270325, -2.963646e-03, -4.917528e-02, 9.75415e-02, -1.004564e-01, 0.0, 0.0, 0.0),
    3: (-8.039746, -5.150944e-02, -5.247068e-02, 3.278602e-02, -5.914838e-02, 0.0, 0.0, 0.0),
    6: (-6.283229, -1.582275e-01, -2.449629e-02, -1.052557e-01, -1.038348e-01, 4.941694e-02, 8.339438e-02, -1.131806e-01),
    7: (0.2360634, 9.188514e-03, -2.048402e-03, -2.086958e-02, 7.115067e-03, 1.389927e-03, -1.191326e-03, 5.152975e-04),
    8: (-3.139332, -1.388668e-01, 4.335681e-02, -2.127754e-03, -1.657294e-03, 7.108948e-05, 7.601098e-05, -1.436767e-05),
    9: (-3.152212, -1.258348e-01, 3.649518e-02, -3.777574e-03, -5.465368e-04, 6.847761e-05, 2.155501e-05, -4.608296e-06),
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

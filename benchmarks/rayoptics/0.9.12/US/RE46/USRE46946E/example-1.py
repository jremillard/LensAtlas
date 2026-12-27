"""USRE46946E/example-1: miniature camera lens, 5 elements, 3.903 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.903 / 2.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.571, 0.55, (1.5247, 56.2)),
    (-7.132, 0.15, None),
    (-3.521, 0.3, (1.6142, 26)),
    (-19.595, 0.28, None),  # 5
    (-1.823, 0.28, (1.585, 29)),
    (-5.912, 0.36, None),
    (3.357, 0.85, (1.5247, 56.2)),
    (-1.613, 0.3, None),
    (-2.617, 0.33, (1.5247, 56.2)),  # 10
    (3.067, 0.3, None),
    (0.0, 0.15, (1.51633, 64.12)),
    (0.0, 0.8823, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1544427, 1.976046e-02, -1.793809e-02, 0.0, 0.0),
    3: (1.06394, 4.713006e-03, -2.94512e-02, 0.0, 0.0),
    5: (141.5349, -2.371673e-02, 1.311554e-02, 0.0, 0.0),
    6: (-2.72379, -1.14738e-02, -4.130846e-02, -3.948624e-03, 5.021037e-02),
    7: (-9.933691, 3.758781e-03, 1.719515e-02, 1.736953e-02, 1.092378e-02),
    8: (-22.41293, -2.578027e-02, -7.694008e-03, -1.375408e-03, 6.496087e-04),
    9: (0.06248352, 1.165596e-01, -3.911326e-02, 1.261679e-02, 1.134638e-04),
    10: (1.999301, 3.503592e-02, -3.907364e-02, 1.551177e-02, -3.231912e-03),
    11: (0.2223974, -9.602329e-02, 7.338596e-03, -1.181135e-03, -3.315528e-04),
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

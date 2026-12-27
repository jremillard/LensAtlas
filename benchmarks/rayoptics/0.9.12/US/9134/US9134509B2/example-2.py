"""US9134509B2/example-2: miniature camera lens, 4 elements, 3.87 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.87 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.769, 0.314, (1.5351, 56.1)),  # 1
    (-2.311, 0.065, None),
    (1.559, 0.692, (1.5351, 56.1)),  # 3: stop
    (18.405, 0.733, None),
    (-0.595, 0.283, (1.6142, 26)),  # 5
    (-0.889, 0.05, None),
    (2.832, 0.82, (1.5351, 56.1)),
    (-22.91, 0.2, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 2.179, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.102, -1.396e-02, 1.004e-03, 2.828e-03, -3.52e-04, 0.0, 0.0, 0.0),
    2: (0.0, 5.59e-02, -1.477e-02, 7.12e-03, -2.292e-04, 0.0, 0.0, 0.0),
    3: (-3.306, 4.392e-02, 8.458e-03, -3.497e-03, -3.472e-02, 0.0, 0.0, 0.0),
    4: (0.0, -6.996e-02, -7.308e-02, 7.469e-02, -6.488e-02, 0.0, 0.0, 0.0),
    5: (-2.444, -5.005e-01, 6.61e-01, 6.555e-01, -1.611e+00, 4.936e-01, 6.199e-01, -3.533e-01),
    6: (-0.768, 6.611e-02, 2.925e-01, 1.666e-01, -3.39e-01, 1.11e-01, 3.197e-02, -1.779e-02),
    7: (-71.94, 1.354e-02, 6.745e-03, -6.162e-03, 1.824e-03, 7.195e-05, -1.196e-04, 1.448e-05),
    8: (0.0, -3.515e-02, 2.49e-02, -8.332e-03, 7.898e-04, 2.375e-04, -4.146e-05, -6.818e-07),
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

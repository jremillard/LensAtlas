"""US8508648B2/example-1: miniature camera lens, 4 elements, 3.65 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.65 / 2.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.999, 0.66, (1.5247, 56.2)),
    (27.793, 0.2, None),
    (9.264, 0.3, (1.6142, 26)),
    (3.154, 0.56, None),  # 5
    (-1.281, 0.42, (1.5434, 56)),
    (-1.055, 0.26, None),
    (1.091, 0.525, (1.5247, 56.2)),
    (0.893, 0.5, None),
    (0.0, 0.3, (1.51633, 64.1)),  # 10
    (0.0, 1.0701, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.4294173, 2.684306e-02, -1.530709e-01, 2.60243e-01, -2.448736e-01, 0.0, 0.0, 0.0),
    3: (0.0, -6.080442e-02, -4.573234e-01, 5.368732e-01, -2.824423e-01, 0.0, 0.0, 0.0),
    4: (0.0, -9.711859e-02, -8.900873e-01, 9.32595e-01, -2.514303e-01, 0.0, 0.0, 0.0),
    5: (7.044876, 8.517387e-03, -6.211149e-01, 8.568767e-01, -6.14247e-01, 1.694307e-01, -4.588471e-03, 0.0),
    6: (-2.468875, 9.20935e-02, -9.063033e-02, -4.852762e-02, 5.447794e-02, 2.64694e-01, -4.069938e-01, 1.595617e-01),
    7: (-0.5012411, -2.467622e-01, 8.211085e-01, -1.150718e+00, 8.110085e-01, -1.142619e-01, -9.475051e-02, 2.929543e-02),
    8: (-10.45995, -1.586746e-01, 1.054576e-01, -5.552878e-02, 1.916989e-02, -3.709117e-03, 2.972517e-04, 0.0),
    9: (-5.570027, -1.470119e-01, 8.479959e-02, -4.342697e-02, 1.508362e-02, -3.432991e-03, 4.622828e-04, -2.861244e-05),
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

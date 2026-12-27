"""US8427759B2/example-3: miniature camera lens, 3 elements, 2.784 mm, f/2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.784 / 2.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.0, 0.425, (1.5247, 56.2)),
    (10.5, 0.225, None),
    (-1.95, 0.3, (1.6142, 26)),
    (13.0, 0.42, None),  # 5
    (1.267, 0.67, (1.5247, 56.2)),
    (1.975, 0.35, None),
    (0.0, 0.3, (1.51633, 64.2)),
    (0.0, 0.5778, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.576999e-02, 8.1729e-01, -1.400075e+00, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.328168e-01, 1.622385e+00, -3.233796e+00, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -5.711823e-01, 5.742309e+00, -1.71977e+01, 1.750999e+01, 4.502805e-01, 0.0, 0.0),
    5: (0.0, -6.01548e-01, 4.288483e+00, -9.464158e+00, 9.509792e+00, -1.288798e+00, 0.0, 0.0),
    6: (-8.025975, -7.341897e-02, -3.577822e-01, 1.143415e+00, -1.888013e+00, 1.747451e+00, -8.718979e-01, 1.823664e-01),
    7: (-1.243082, -2.450392e-01, 9.29942e-02, -1.694575e-02, -3.649049e-02, 2.631459e-02, -5.742159e-03, -3.280138e-04),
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

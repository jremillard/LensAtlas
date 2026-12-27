"""US8941930B2/example-5: miniature camera lens, 3 elements, 1.56 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.56 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.88, 0.329, (1.5351, 56.1)),  # 1: stop
    (84.278, 0.217, None),
    (-0.703, 0.298, (1.5351, 56.1)),
    (-0.779, 0.257, None),
    (0.511, 0.206, (1.5351, 56.1)),  # 5
    (0.448, 0.3, None),
    (0.0, 0.21, (1.5163, 64.1)),
    (0.0, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-9.692, 1.634e+00, -8.463e+00, 3.312e+01, -1.021e+02, 1.954e+01, 0.0, 0.0),
    2: (0.0, -1.502e-01, -5.393e+00, -7.455e+00, 1.753e+02, -7.763e+02, 0.0, 0.0),
    3: (-1.565, -1.394e-01, -2.613e+01, 3.678e+02, -2.49e+03, 8.554e+03, -6.906e+03, -2.761e+04),
    4: (0.0, -1.057e+00, 1.187e+01, -6.495e+01, 2.81e+02, -3.047e+02, -4.977e+02, 6.221e+02),
    5: (-2.448, -1.301e+00, 2.661e+00, -4.384e+00, 4.78e+00, -2.619e+00, 5.12e-01, 0.0),
    6: (-2.23, -9.976e-01, 1.557e+00, -1.408e+00, 2.184e-01, 5.681e-01, -3.095e-01, 1.956e-02),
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

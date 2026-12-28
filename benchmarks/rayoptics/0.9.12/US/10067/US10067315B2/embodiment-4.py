"""US10067315B2/embodiment-4: wide-angle lens, 5 elements, 1.013 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.013 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.512, 1.227, (1.583, 59.4)),  # 1
    (4.074, 2.196, None),
    (-9.877, 1.131, (1.535, 55.7)),
    (1.164, 0.359, None),
    (1.81, 1.26, (1.636, 23.9)),  # 5
    (-10.125, 0.454, None),
    (0.0, 0.419, None),  # 7: stop
    (4.305, 2.127, (1.535, 55.7)),
    (-1.063, 0.1, None),
    (2.138, 0.467, (1.535, 55.7)),  # 10
    (1.686, 0.509, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.453, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-48.038, -6.1938e-04, -1.2647e-04, -1.8048e-06, 3.8228e-06, -2.1427e-07),
    4: (-0.50968, -5.6331e-02, -2.1117e-02, 6.1287e-04, 1.8181e-04, -4.0696e-04),
    5: (-0.055547, 2.3674e-03, -1.1668e-02, -1.9075e-03, 1.0866e-03, -1.7308e-04),
    6: (-3.6371, 6.7639e-02, -1.0009e-01, 1.2567e-01, -8.024e-02, 1.8096e-02),
    8: (-64.015, 1.5483e-02, 4.553e-03, -4.1206e-03, 2.2282e-04, -6.2233e-05),
    9: (-1.254, -1.3189e-02, 4.9595e-03, 6.9072e-04, 4.1304e-04, -6.2233e-05),
    10: (-13.71, -2.034e-02, -3.7299e-03, -3.4246e-04, -6.4514e-05, 7.8409e-05),
    11: (-11.102, 7.6055e-03, 4.5033e-04, -1.5931e-03, -1.7098e-04, 6.2233e-05),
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

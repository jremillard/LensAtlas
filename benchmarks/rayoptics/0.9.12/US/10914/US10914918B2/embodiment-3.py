"""US10914918B2/embodiment-3: miniature camera lens, 6 elements, 4.268 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.268 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.24, None),  # 1: stop
    (2.034, 0.355, (1.508, 38)),
    (2.158, 0.101, None),
    (4.031, 0.434, (2.064, 55.9)),
    (46.229, 0.043, None),  # 5
    (6.581, 0.267, (1.626, 23.5)),
    (3.072, 0.369, None),
    (9.652, 0.432, (1.501, 55.8)),
    (-17.407, 0.561, None),
    (-3.453, 0.407, (1.933, 21.4)),  # 10
    (-6.075, 0.29, None),
    (1.045, 0.652, (1.516, 55.7)),
    (0.949, 0.612, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.609, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.69855, -3.3424862e-02, 2.6024485e-02, -2.6248943e-02, 8.174993e-03, -8.518451e-03, 6.276947e-03, -1.433715e-03),
    3: (0.36777, -6.2049227e-02, -7.0572674e-02, 4.7162221e-02, 4.55286e-03, -1.9432718e-02, 1.167679e-03, 2.994674e-03),
    4: (-2.3011, 1.2571486e-02, -4.3570359e-02, -8.692815e-03, 4.0452261e-02, -2.1044006e-02, 1.963022e-03, 3.24387e-04),
    5: (1200.3, 5.897362e-03, 1.7846305e-02, -1.2089097e-01, 7.409016e-02, 1.27961e-02, -1.5086352e-02, 1.203787e-03),
    6: (22.315, -8.5503956e-02, 1.2307141e-02, -4.842708e-02, -3.5032002e-02, 8.7350239e-02, -3.0489158e-02, 6.04501e-04),
    7: (-15.366, -3.3475179e-02, 3.7943745e-02, -1.1665501e-01, 1.9048649e-01, -1.3267977e-01, 3.3475503e-02, -3.75098e-04),
    8: (-92.894, -2.7608595e-02, -9.993303e-03, 7.1174015e-02, -5.3044127e-02, -1.264919e-03, 2.3280994e-02, -8.988891e-03),
    9: (70.268, -2.4062707e-02, -6.7814956e-02, 1.2764173e-01, -9.7485364e-02, 4.3147186e-02, -5.989696e-03, -8.37392e-04),
    10: (-10.104, 1.2289089e-01, -2.8174385e-01, 3.890459e-01, -4.372819e-01, 3.054274e-01, -1.1632907e-01, 1.7884897e-02),
    11: (-72.691, -1.0112739e-01, 2.0814729e-01, -2.6240264e-01, 1.7465538e-01, -6.5164642e-02, 1.27e-02, -9.9e-04),
    12: (-5.5922, -1.0112739e-01, 2.9005557e-02, -3.610528e-03, 1.77218e-05, 4.35e-05, 2.7e-06, -8.52e-07),
    13: (-4.3663, -1.24741e-01, 1.7481343e-02, -2.691505e-03, 1.84479e-04, 2.58e-06, -7.11e-07, -8.93e-09),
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

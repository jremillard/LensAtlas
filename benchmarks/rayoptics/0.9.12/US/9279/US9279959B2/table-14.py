"""US9279959B2/table-14: miniature camera lens, 6 elements, 4.65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.65 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.794, 0.699, (1.544, 56.1)),  # 1
    (-121.24, 0.04, None),
    (0.0, 0.0, None),  # 3: stop
    (4.256, 0.295, (1.64, 23.3)),
    (1.918, 0.273, None),  # 5
    (13.299, 0.28, (1.64, 23.3)),
    (9.025, 0.207, None),
    (39.632, 0.527, (1.544, 56.1)),
    (-4.057, 0.395, None),
    (-1.108, 0.332, (1.64, 23.3)),  # 10
    (-1.359, 0.203, None),
    (2.717, 1.0, (1.535, 55.7)),
    (1.835, 0.276, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.792, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.53e-03, 1.12789e-02, -2.6632e-02, 2.08755e-02, -6.557e-03, -1.211e-03),
    2: (0.0, -1.6152e-02, 7.02148e-02, -1.12037e-01, 8.03906e-02, -2.903e-02, 2.6039e-03),
    4: (-61.19369, 3.39733e-02, -1.339e-03, -1.1758e-02, 5.1128e-03, 4.664e-04, 0.0),
    5: (-1.897025, -1.9301e-02, 7.07356e-02, -3.9424e-02, 9.6738e-03, 3.6187e-03, 0.0),
    6: (0.0, -6.6794e-02, 7.88343e-02, -9.9791e-02, 8.7585e-02, -2.5764e-02, -7.01e-04),
    7: (1.6902788, -9.5432e-02, 8.40904e-02, -7.4629e-02, 5.92147e-02, -9.667e-03, 0.0),
    8: (0.0, -9.058e-02, 2.1316e-02, -1.762e-02, 1.8252e-02, 5.705e-03, -4.48e-03),
    9: (0.0, -1.42e-02, -2.763e-02, 2.1958e-02, -5.42e-03, 1.585e-03, -6.1e-04),
    10: (-4.8093, -4.228e-02, 1.1198e-02, -7.37e-03, 1.28e-02, -7.31e-03, 8.97e-04),
    11: (-4.58461, -4.457e-02, 9.496e-03, 6.389e-03, -5.1e-04, -1.07e-03, 1.95e-04),
    12: (-15.86686, -8.9948e-02, 1.81961e-02, -1.95e-04, -2.72e-04, 2.1e-05, 0.0),
    13: (-7.60467, -3.67e-02, 5.514e-03, -6.5e-04, 2.96e-05, 1.4e-07, 0.0),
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

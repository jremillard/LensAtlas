"""USRE46034E/example-5: miniature camera lens, 5 elements, 3.871 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.871 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.393, 0.5, (1.6779, 55.5)),
    (-3.334, 0.3, (1.66446, 36)),
    (41.657, 0.4272, None),
    (-1.904, 0.264, (1.585, 29)),  # 5
    (-4.245, 0.6695, None),
    (4.525, 0.8798, (1.5247, 56.2)),
    (-1.707, 0.4993, None),
    (-2.515, 0.3234, (1.585, 29)),
    (3.495, 0.1, None),  # 10
    (0.0, 0.5, (1.51633, 64.12)),
    (0.0, 0.5945, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.191111, -9.435404e-03, -3.285189e-02, 3.67207e-02, -3.270308e-02),
    5: (-1.984333, -1.805977e-02, -2.675334e-02, 7.933052e-04, 1.631158e-02),
    6: (-0.5661022, -1.709355e-02, -1.717627e-03, -5.550278e-03, 4.049249e-03),
    7: (-4.220498, -8.6408444e-03, -8.170485e-04, -6.51124e-05, 2.03359e-05),
    8: (0.03300032, 1.125967e-01, -3.672376e-02, 1.170047e-02, 3.40999e-04),
    9: (1.781895, 6.458725e-03, -5.275346e-02, 1.858108e-02, -1.882214e-03),
    10: (-0.5273886, -9.506179e-02, 6.538888e-03, -7.519095e-04, 1.760657e-05),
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

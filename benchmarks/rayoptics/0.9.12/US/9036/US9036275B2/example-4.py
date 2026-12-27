"""US9036275B2/example-4: miniature camera lens, 5 elements, 3.74 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.74 / 2.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (1.528, 0.62, (1.5447, 56.2)),
    (-12.79, 0.05, None),
    (1000.0, 0.27, (1.6347, 23.9)),
    (2.531, 0.34, None),  # 5
    (3.219, 0.32, (1.6347, 23.9)),
    (3.675, 0.44, None),
    (-8.967, 0.7, (1.5447, 56.2)),
    (-1.036, 0.26, None),
    (-1.822, 0.45, (1.5305, 55.7)),  # 10
    (1.931, 0.4, None),
    (0.0, 0.15, (1.5163, 64.1)),
    (0.0, 0.38899, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.22757, -7.0377e-03, -6.5062e-03, -4.9019e-02, 2.1522e-02, 1.2909e-02, -7.5246e-02),
    3: (-29.996, 5.6998e-03, -9.361e-02, 4.4027e-02, -4.5548e-02, -5.6013e-02, 4.9096e-02),
    4: (-29.991, 1.8247e-02, 6.9762e-02, -1.2346e-01, 2.9252e-02, 9.0823e-02, -2.743e-02),
    5: (-11.039, 8.2827e-02, 7.3444e-02, -1.9375e-02, -1.3815e-02, 1.0918e-02, 4.3951e-02),
    6: (-1.3597, -1.665e-01, 3.9579e-02, 1.9115e-02, -4.3776e-02, 5.3929e-02, -3.4995e-02),
    7: (-27.903, -6.0605e-02, -3.2841e-02, 1.5432e-02, 1.5738e-02, 1.8178e-03, -3.7748e-03),
    8: (28.536, -1.359e-02, 4.1805e-02, -3.8477e-02, -2.634e-03, 1.0806e-02, -2.3676e-03),
    9: (-2.9942, -4.7786e-03, 5.7292e-02, -2.0301e-02, -8.6708e-04, 1.3247e-03, -1.6096e-04),
    10: (-9.2067, -5.4775e-02, 1.8282e-02, 1.6077e-04, -4.4227e-04, -7.6147e-06, 6.9507e-06),
    11: (-11.07, -6.6057e-02, 1.9574e-02, -4.3202e-03, 3.7037e-04, -1.1757e-05, 1.138e-06),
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

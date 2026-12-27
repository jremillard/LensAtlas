"""US9116325B2/example-5: miniature camera lens, 5 elements, 3.26 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.26 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.11, None),  # 1: stop
    (1.584, 0.46, (1.5447, 56.2)),
    (-26.6, 0.09, None),
    (2.584, 0.23, (1.6347, 23.9)),
    (1.171, 0.29, None),  # 5
    (3.877, 0.46, (1.5447, 56.2)),
    (-100.0, 0.42, None),
    (-2.441, 0.55, (1.5447, 56.2)),
    (-0.854, 0.16, None),
    (-100.0, 0.52, (1.5447, 56.2)),  # 10
    (1.037, 0.55, None),
    (0.0, 0.11, (1.5163, 64.1)),
    (0.0, 0.298399, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.4626, 4.5262e-03, -2.3344e-02, 9.4489e-02, -1.6927e-02, 0.0),
    3: (28.218, 5.9211e-02, 3.309e-02, 1.1297e-01, 0.0, 0.0),
    4: (-22.401, -7.5719e-02, 1.7672e-01, -9.0738e-02, 0.0, 0.0),
    5: (-2.8112, -1.3406e-01, 3.8027e-01, -3.8075e-01, 1.6039e-01, 0.0),
    6: (7.6546, -3.5377e-02, -3.9113e-02, 8.8318e-02, -3.0666e-02, 0.0),
    7: (-30.0, 7.3346e-03, -1.9396e-02, -4.2205e-02, 2.4064e-02, 2.3689e-02),
    8: (-29.729, -1.9297e-01, 3.0092e-01, -2.1363e-01, 4.0735e-02, 7.0424e-03),
    9: (-4.0894, -2.0443e-01, 2.2485e-01, -5.7643e-02, 0.0, 0.0),
    10: (30.0, -1.2286e-01, 6.0396e-02, -1.041e-02, 5.6099e-04, 0.0),
    11: (-7.6986, -7.9815e-02, 2.2668e-02, -4.8968e-03, 4.1456e-04, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))

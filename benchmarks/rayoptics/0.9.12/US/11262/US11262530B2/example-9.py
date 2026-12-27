"""US11262530B2/example-9: camera lens, 4 elements, 12 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 12 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (3.01, 1.3, (1.544, 55.86)),
    (64.3847, 0.1723, None),
    (0.0, -0.1493, None),  # 4: stop
    (16.4103, 0.3317, (1.661, 20.37)),  # 5
    (5.2414, 1.7822, None),
    (4.671, 0.657, (1.535, 55.66)),
    (3.4569, 1.0017, None),
    (0.0, 0.3921, (1.661, 20.37)),
    (0.0, 0.0506, None),  # 10
    (7.1949, 0.3, (1.535, 55.66)),
    (5.0957, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.0633, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.645754e-03, 3.334878e-04, -1.123926e-04, -9.534742e-06, 0.0, 0.0, 0.0),
    3: (0.0, -2.397643e-03, 1.19493e-03, -1.706964e-04, -1.841871e-05, 1.696436e-06, 1.833963e-07, 0.0),
    5: (0.0, 1.949896e-03, -3.4021e-03, 2.536343e-03, -5.561909e-04, 3.828115e-05, 0.0, 0.0),
    6: (-6.06, 6.667911e-03, 1.097536e-03, -2.536546e-03, 2.488786e-03, -8.861881e-04, 1.314407e-04, -7.143206e-06),
    7: (0.0, -3.730951e-03, -1.337562e-02, 2.071262e-02, -1.035053e-02, 2.655671e-03, -3.043226e-04, 3.764424e-06),
    8: (0.0, -2.707631e-02, 9.561404e-03, -1.623249e-03, 5.718394e-03, -2.752446e-03, 4.265143e-04, 0.0),
    9: (0.0, -6.140554e-02, 7.594958e-03, -1.991526e-02, 1.814284e-02, -5.117449e-03, -6.765266e-04, 3.733183e-04),
    10: (0.0, -2.274131e-01, 3.570964e-01, -3.970538e-01, 2.592511e-01, -9.748865e-02, 1.936763e-02, -1.554972e-03),
    11: (0.0, -3.399072e-01, 5.153713e-01, -5.265244e-01, 3.212605e-01, -1.146055e-01, 2.209945e-02, -1.77357e-03),
    12: (-9.0, -1.12262e-01, 9.699879e-02, -7.579951e-02, 3.756514e-02, -1.092058e-02, 1.700749e-03, -1.09903e-04),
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

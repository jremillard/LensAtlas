"""US9207432B2/example-6: miniature camera lens, 5 elements, 3.874 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.874 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.23, None),  # 1: stop
    (1.40302, 0.536, (1.535, 56.3)),
    (94.0264, 0.12, None),
    (-4.38966, 0.209, (1.634, 23.8)),
    (18.6181, 0.304, None),  # 5
    (-82.91422, 0.391, (1.53, 55.8)),
    (-3.00722, 0.219, None),
    (-0.97817, 0.252, (1.614, 25.6)),
    (-1.04567, 0.497, None),
    (-35.04061, 0.991, (1.53, 55.8)),  # 10
    (2.11564, 0.342, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1929274, -3.6582269e-03, -2.0720866e-02, -4.7021522e-02, 3.8758795e-02, 1.6736319e-02, -1.8052039e-01, 0.0),
    3: (999.9998, -1.4710005e-02, -6.6508007e-02, -2.6685417e-03, -1.2598288e-01, -9.7191051e-03, 7.3743368e-02, 0.0),
    4: (-11.75949, 1.1707542e-01, -9.7558111e-02, 6.0580496e-02, -4.8924941e-02, -3.8113774e-02, 1.5449045e-01, 0.0),
    5: (-100.195923, 1.9059329e-01, -9.5154517e-02, 1.7736887e-01, 5.2135545e-04, 9.306154e-02, -5.2231174e-02, 0.0),
    6: (-98.593801, -8.364856e-02, -7.6281678e-02, 4.4851082e-02, 1.9608706e-02, -3.6127539e-02, 1.1210041e-01, -1.8047923e-02),
    7: (2.2674032, 8.2241053e-03, -4.8470453e-02, -4.8085668e-03, 3.2770793e-02, -2.9901686e-02, 8.4285463e-03, 0.0),
    8: (-1.77191586, 9.7700986e-02, -2.783954e-02, 9.0156473e-02, -9.2510834e-02, 2.8672641e-02, 1.0293244e-02, -1.7776975e-02),
    9: (-0.65594056, 1.4837661e-01, -1.1526581e-02, 3.843038e-02, 6.8806759e-03, -7.3258955e-03, -3.0482402e-03, 1.7246014e-03),
    10: (553.00013, -1.7983138e-01, 6.5666068e-02, -2.5863766e-02, 1.9159902e-03, 1.4577133e-03, 2.5651252e-04, -4.611742e-05),
    11: (-11.493367, -5.6349214e-02, 1.5582396e-02, -3.6036205e-03, 2.2335691e-04, 3.4991377e-05, -5.1336916e-06, 0.0),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

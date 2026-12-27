"""US9335515B2/example-4: miniature camera lens, 5 elements, 4.061 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.061 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.22703, 0.634, (1.544, 55.9)),  # 1
    (13.97925, 0.029, None),
    (0.0, 0.031, None),  # 3: stop
    (-11.5119, 0.25, (1.632, 23.4)),
    (4.3482, 0.282, None),  # 5
    (-6.6671, 0.37, (1.632, 23.4)),
    (-9.09017, 0.58, None),
    (-2.61754, 0.424, (1.544, 55.9)),
    (-1.23551, 0.282, None),
    (12.82199, 0.441, (1.544, 55.9)),  # 10
    (1.2889, 0.3, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 0.532, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.2423734, 2.8123464e-01, -1.8160907e-01, 3.6627911e-01, -6.0709238e-01, 6.5200054e-01, -2.9617834e-01),
    2: (-21.000009, 3.0173843e-02, 1.2066873e-03, 1.5392942e-01, 6.1379207e-01, 7.4516451e-01, -2.8929518e-01),
    4: (-21.000009, 8.8527938e-02, 1.4073481e-01, -5.5819575e-01, 1.1830479e+00, -1.3980197e+00, 8.3869197e-01),
    5: (9.000009, 3.9010611e-02, 6.2704527e-01, -2.8476235e+00, 7.9344925e+00, -1.1577294e+01, 7.6250131e+00),
    6: (-21.000005, -1.087011e-01, -4.3063559e-01, 9.1544946e-01, 1.6057649e+00, 1.7412428e+00, -1.0833441e+00),
    7: (9.000009, -3.0962616e-02, -3.4926949e-01, 8.4461541e-01, -1.2022191e+00, 9.5400949e-01, -2.8579136e-01),
    8: (3.0624369, 3.9554427e-02, 2.4972981e-01, -8.0484376e-01, 8.6467416e-01, -4.6306956e-01, 1.0630878e-01),
    9: (-8.6578967, -2.0224009e-01, 4.952505e-01, -6.6894814e-01, 4.3039164e-01, -1.343878e-01, 1.6543696e-02),
    10: (-16.232657, -1.004043e-01, 1.9567038e-02, 7.431681e-03, -3.8164869e-03, 6.1751569e-04, -3.5524734e-05),
    11: (-8.5639652, -7.4387761e-02, 2.0415344e-02, -4.8507614e-03, 7.4329729e-04, -6.8437028e-05, 3.0172355e-06),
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

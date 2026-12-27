"""US11347030B2/table-1: miniature camera lens, 7 elements, 4.966 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.966 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (0.0, -0.445, None),
    (2.304, 0.783, (1.545, 56)),
    (88.9, 0.04, None),
    (3.841, 0.23, (1.608, 26.9)),  # 5
    (2.195, 0.466, None),
    (18.743, 0.231, (1.671, 19.5)),
    (8.569, 0.238, None),
    (16.112, 0.606, (1.545, 56)),
    (-4.953, 0.404, None),  # 10
    (-1.217, 0.37, (1.608, 26.9)),
    (-1.845, 0.04, None),
    (1.562, 0.498, (1.545, 56)),
    (3.3, 1.049, None),
    (-4.722, 0.38, (1.509, 56.5)),  # 15
    (6.051, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.448, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.30532, 6.03196e-04, 6.3423e-03, -9.72174e-03, 6.11484e-03, -2.26515e-03, 2.21091e-04, 0.0),
    4: (58.1709, -4.25193e-02, 6.59107e-02, -5.91249e-02, 2.82565e-02, -7.21506e-03, 7.15565e-04, 0.0),
    5: (-5.91105, -1.0034e-01, 1.19187e-01, -9.27288e-02, 5.10058e-02, -1.59579e-02, 2.43034e-03, 0.0),
    6: (-5.82023, -1.86991e-02, 3.47875e-02, -3.37461e-02, 2.50671e-02, -1.12741e-02, 2.02348e-03, 0.0),
    7: (-99.0, -4.31764e-02, 2.02107e-02, -7.78648e-02, 7.66115e-02, -3.84784e-02, 7.77245e-03, 0.0),
    8: (-67.3586, -3.39999e-02, 2.82806e-02, -6.25213e-02, 5.7029e-02, -2.33303e-02, 3.93678e-03, 0.0),
    9: (-34.2875, -5.79503e-02, 5.21786e-02, -6.55491e-02, 5.2158e-02, -1.86763e-02, 2.41644e-03, 0.0),
    10: (-0.88338, -5.18251e-02, 3.59111e-02, -5.04804e-02, 4.3279e-02, -1.50636e-02, 1.81523e-03, 0.0),
    11: (-5.2625, -2.09645e-02, -3.17745e-02, 2.74893e-02, 3.91643e-03, -7.41082e-03, 2.07046e-03, -1.84476e-04),
    12: (-0.82618, 4.59461e-02, -6.11074e-02, 5.30175e-02, -2.35045e-02, 6.02808e-03, -8.14669e-04, 4.3764e-05),
    13: (-7.0708, 2.55357e-02, -3.4744e-02, 1.40896e-02, -3.2568e-03, 3.70484e-04, -1.55394e-05, -2.74692e-08),
    14: (-6.65914, 2.76443e-02, -3.9658e-02, 1.6625e-02, -3.96122e-03, 5.5009e-04, -4.11444e-05, 1.27412e-06),
    15: (-12.5036, -7.53149e-02, 7.20264e-03, 4.36238e-03, -1.24385e-03, 1.39735e-04, -7.44489e-06, 1.54848e-07),
    16: (0.20415, -6.62641e-02, 9.96535e-03, 7.56385e-04, -4.48416e-04, 5.79979e-05, -3.22535e-06, 6.69547e-08),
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

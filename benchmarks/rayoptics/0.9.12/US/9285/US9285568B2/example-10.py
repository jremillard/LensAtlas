"""US9285568B2/example-10: miniature camera lens, 6 elements, 3.907 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.907 / 2.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.028, 0.515, (1.5414, 50.51)),  # 1: stop
    (2.053, 0.04, None),
    (2.033, 0.889, (1.5346, 56.27)),
    (-2.357, 0.04, None),
    (-26.249, 0.2, (1.6504, 21.54)),  # 5
    (2.34, 0.312, None),
    (-2.481, 0.269, (1.6504, 21.54)),
    (-7.028, 0.04, None),
    (1.887, 0.4, (1.6445, 22.1)),
    (7.201, 0.902, None),  # 10
    (2.001, 0.4, (1.5486, 45.68)),
    (0.977, 0.202, None),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.41, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    1: (-5.85369, 0.0, 3.35501e-02, 0.0, -3.5606e-02, 0.0, -4.82153e-03, 0.0, -5.53545e-03, 0.0, 0.0, 0.0, 0.0),
    2: (-16.5715, 0.0, -2.12855e-02, 0.0, -7.75558e-02, 0.0, 4.23542e-02, 0.0, -1.56345e-02, 0.0, 0.0, 0.0, 0.0),
    3: (-15.0791, -8.9014e-04, 3.96962e-02, -9.82935e-03, -1.91168e-02, 3.39283e-03, 3.73551e-02, 2.51224e-03, -1.38321e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-21.2601, 9.54624e-04, -1.56402e-02, -2.51112e-04, 4.02927e-02, 5.85961e-03, 2.60189e-03, 3.30511e-03, -2.28757e-02, 7.13302e-04, 9.21362e-03, 0.0, 0.0),
    5: (-29.9949, -9.93114e-03, -9.56665e-02, 7.32403e-03, -8.13829e-03, 2.41453e-03, 3.3488e-02, 5.50767e-04, -1.2061e-02, 3.84118e-04, 5.75529e-03, 0.0, 0.0),
    6: (-25.0541, 9.92556e-03, 1.30589e-03, -3.05132e-02, -5.52404e-02, -3.03395e-03, 4.03547e-02, 1.2941e-03, -6.57888e-03, -1.54882e-03, 1.07823e-02, 0.0, 0.0),
    7: (-30.0, 5.09786e-02, 1.98259e-02, -4.11609e-03, -2.12627e-02, -8.30507e-03, -2.91726e-02, -1.98886e-04, 4.13313e-02, 1.61027e-03, -1.15235e-02, 0.0, 0.0),
    8: (3.49869, 1.00595e-02, -3.04836e-02, 1.6815e-03, 4.01662e-02, 8.95118e-04, 7.98175e-03, -4.79983e-05, 8.12906e-04, -2.75854e-04, -2.61365e-03, 0.0, 0.0),
    9: (-13.783, -2.29668e-02, -2.41447e-02, 4.41614e-03, 2.70935e-02, -8.54235e-04, -1.02595e-02, -5.29503e-04, 2.27931e-03, 2.1261e-04, -5.37058e-04, 0.0, 0.0),
    10: (13.2512, -3.02257e-02, -6.80171e-03, 6.0978e-03, -6.30469e-03, 1.22457e-05, 6.78715e-03, -4.42513e-04, -2.34511e-03, -1.5295e-06, 1.5827e-04, 0.0, 0.0),
    11: (-29.7053, -4.20303e-02, -1.94863e-01, 1.41765e-02, 4.06434e-02, -3.06697e-03, 2.1797e-03, 3.90296e-04, -3.05802e-03, 2.54288e-04, 5.31509e-04, -4.2407e-05, -2.1569e-05),
    12: (-7.92777, -3.23657e-02, -4.64171e-02, -1.88359e-02, 2.55955e-02, 2.7901e-03, -6.35075e-03, -5.87296e-04, 9.77771e-04, 1.18064e-06, -4.44237e-05, 1.16347e-05, -6.51825e-06),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))

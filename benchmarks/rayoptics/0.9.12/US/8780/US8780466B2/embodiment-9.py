"""US8780466B2/embodiment-9: miniature camera lens, 5 elements, 2.12 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.12 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (1.086, 0.295, (1.53, 55.8)),
    (1.812, 0.073, None),
    (1.353, 0.22, (1.53, 55.8)),
    (1.429, 0.139, None),  # 5
    (-10.582, 0.368, (1.535, 56.3)),
    (-0.988, 0.162, None),
    (-0.507, 0.24, (1.632, 23.4)),
    (-0.771, 0.03, None),
    (0.568, 0.257, (1.53, 55.8)),  # 10
    (0.505, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.458, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.58867, -8.0261e-02, 6.0623e-01, -1.7218e+00, 4.0804e+00, -6.8923e+00, -1.6901e+01, 0.0),
    3: (-66.984, -3.81e-01, 2.1668e-01, 6.7679e-01, -7.2498e+00, 1.1038e+01, 5.6134e+01, 0.0),
    4: (-27.659, -1.0142e+00, -3.8787e-01, 3.4345e+00, -2.7249e+00, 7.5682e+00, -4.9468e+00, 0.0),
    5: (-1.6151, -9.9782e-01, 2.3224e-01, -1.2878e-01, -1.8875e+00, -2.9876e+00, 8.8042e-01, 0.0),
    6: (20.0, -1.2957e-01, -7.5817e-01, -4.7987e-01, -1.5941e-01, -2.9322e-01, -3.9424e+00, -2.1219e+00),
    7: (-0.12163, -1.7851e-01, 4.5005e-01, -6.8514e-01, 1.2719e+00, 4.3919e+00, -1.2342e+00, 0.0),
    8: (-3.5814, -3.6283e-01, -4.6237e-01, 1.9507e+00, -7.7655e-01, 1.8893e+00, 2.7844e+00, -4.0841e+00),
    9: (-0.89916, 6.4676e-01, -8.0417e-01, 3.6074e-01, 7.7822e-01, 2.1894e-01, -1.3331e-01, 1.8339e-01),
    10: (-3.9638, -4.8584e-01, 1.0193e-01, -1.1711e-01, 1.831e-02, 1.1139e-01, 1.6245e-01, -1.4253e-01),
    11: (-3.09, -4.1382e-01, 1.9383e-01, -6.2107e-02, -6.4907e-03, -1.4557e-03, 5.606e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

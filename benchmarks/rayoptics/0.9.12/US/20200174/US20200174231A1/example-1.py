"""US20200174231A1/example-1: camera lens, 11 elements, 44.69 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 44.69 / 2.88

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    16: (0.0, 0.0, 2.5111094e-06, -8.1916033e-07, 3.0328098e-08, 4.4686427e-09, -2.4426688e-10, -1.0799226e-11, 6.563773e-13, 1.3638985e-14, -5.6762959e-16),
    17: (0.0, 0.0, 1.0876283e-05, -1.3848879e-06, 1.6586534e-07, -7.3663085e-09, -3.4202876e-10, 5.5683892e-11, -1.3869137e-12, -7.6139587e-14, 3.4342285e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (435.40597, 1.5, (1.56732, 42.82)),  # 1
    (23.79676, 6.08, None),
    (110.98748, 1.3, (1.48749, 70.44)),
    (34.22014, 2.5, None),
    (35.40258, 4.38, (1.83481, 42.72)),  # 5
    (100.9749, 6.8, None),
    (27.48194, 6.75, (1.6516, 58.55)),
    (-99.97934, 3.08, None),
    (-88.16734, 8.15, (1.497, 81.61)),
    (-15.765, 0.91, (1.51742, 52.43)),  # 10
    (-108.42504, 4.74, None),
    (0.0, 9.3, None),  # 12: stop
    (-14.84708, 0.9, (1.69895, 30.05)),
    (152.32, 6.01, (1.497, 81.61)),
    (-25.00776, 0.15, None),  # 15
    (117.41651, 8.5, (1.854, 40.38)),
    (-31.18464, 1.89, None),
    (-49.99927, 3.03, (1.85026, 32.27)),
    (-36.429, 1.41, (1.58144, 40.75)),
    (0.0, 25.0, None),  # 20
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 4.617, None),
]


def build():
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))

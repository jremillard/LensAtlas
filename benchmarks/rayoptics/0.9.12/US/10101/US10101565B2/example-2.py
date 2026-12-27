"""US10101565B2/example-2: camera lens, 7 elements, 17.22 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 17.22 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.04682, 0.799, (1.65985, 32.88)),  # 1
    (6.51726, 2.273, (1.89725, 40.09)),
    (42.89811, 1.772, None),
    (0.0, 1.585, None),  # 4: stop
    (-9.22076, 0.355, (1.65958, 32.89)),  # 5
    (6.75244, 2.959, (1.88791, 40.87)),
    (-10.27358, 0.849, None),
    (-9.70997, 1.55, (1.56867, 58.5)),
    (-15.23656, 4.346, None),
    (-61.35877, 1.55, (1.68201, 31.43)),  # 10
    (108.27767, 0.3, None),
    (35.59856, 4.32, (1.54296, 64.99)),
    (-108.10058, 2.0, None),
    (0.0, 1.3, (1.49784, 54.98)),
    (0.0, 0.896, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 1.3782299e-03, -5.2704746e-03, 3.2562061e-03, -7.3453167e-04, -5.315473e-04, 4.3143664e-04, -1.0661512e-04, -2.6101993e-05, 3.1014344e-05, -7.7843494e-06, -1.7598526e-06, 1.2282003e-06, -9.1400111e-08, -6.0780749e-08, 1.2422185e-08, 5.0715494e-10, -3.267099e-10, 2.3715117e-11),
    9: (-1.0, 1.6676754e-03, -3.305791e-03, 1.2674642e-03, -1.722793e-05, -1.8816678e-04, 5.2122875e-05, 7.3067644e-06, -5.7435366e-06, 6.1784788e-07, 2.4421585e-07, -7.3846731e-08, -1.4281926e-09, 2.9383168e-09, -1.9017262e-10, -5.539261e-11, 5.8931351e-12, 3.9500901e-13, -5.2537361e-14),
    10: (-1.0, 7.1558711e-03, -4.4459561e-03, 6.4303881e-04, 1.7054825e-04, -6.8588766e-05, 8.1708506e-07, 2.4068874e-06, -1.9119689e-07, -4.5565812e-08, 5.3556234e-09, 5.5520932e-10, -8.1079002e-11, -4.5666182e-12, 7.6613099e-13, 2.2543952e-14, -4.1566794e-15, -5.1407856e-17, 9.8548274e-18),
    11: (-1.0, 5.5995896e-03, -2.4147182e-03, 1.0046269e-04, 1.3210911e-04, -2.6945711e-05, -1.401778e-06, 8.5597722e-07, -3.0793305e-08, -1.2220938e-08, 9.4511872e-10, 8.3880499e-11, -9.926694e-12, -1.6324147e-13, 4.3910479e-14, -7.0076669e-16, -6.5763255e-17, 3.7685905e-18, -1.0414383e-19),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))

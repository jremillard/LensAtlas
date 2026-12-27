"""US9995906B2/embodiment-5: miniature camera lens, 4 elements, 1.051 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.051 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.965973713, 0.442, (1.544, 55.96)),  # 1
    (-1.71074324, 0.05, None),
    (0.0, 0.059, None),  # 3: stop
    (1.12429586, 0.423, (1.544, 55.96)),
    (-0.911521218, 0.124, None),  # 5
    (-0.239071444, 0.175, (1.642, 22.46)),
    (-0.478697848, 0.054, None),
    (0.390829208, 0.244, (1.544, 55.96)),
    (0.732585852, 0.136, None),
    (0.0, 0.21, (1.517, 64.13)),  # 10
    (0.0, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (18.08852, 8.568405e-01, -1.620753e+01, 3.955326e+02, -5.636089e+03, 5.015077e+04, -2.627618e+05, 7.245452e+05, -7.701193e+05, 1.874244e+01),
    2: (-48.73929, -1.970879e+00, 9.97436e+01, -2.750912e+03, 3.732064e+04, -2.600603e+05, 9.227643e+05, -2.134561e+06, 5.176547e+06, 0.0),
    4: (3.967247, 6.632219e-01, -5.266896e+01, 1.613177e+03, -4.270512e+04, 6.790383e+05, -6.197433e+06, 2.912419e+07, -5.535295e+07, 0.0),
    5: (-27.54165, -4.4737e+00, 3.724429e+01, -4.908114e+02, -4.444289e+02, 4.144409e+04, -2.576676e+05, 5.267012e+05, -1.326747e+05, 0.0),
    6: (-3.925974, -1.269221e+01, 3.231947e+02, -5.598602e+03, 5.837568e+04, -3.636804e+05, 1.374371e+06, -3.006163e+06, 3.050941e+06, 0.0),
    7: (-0.3576733, -1.694933e+00, 9.274356e+01, -1.026806e+03, 6.008212e+03, -1.217443e+04, -2.991741e+04, 1.681686e+05, -1.9066e+05, 0.0),
    8: (-11.7502, 3.411335e+00, -5.548417e+01, 5.379683e+02, -3.908964e+03, 1.970459e+04, -6.374294e+04, 1.168351e+05, -9.146103e+04, 0.0),
    9: (-34.51564, 2.713018e+00, -2.975852e+01, 1.747728e+02, -6.49497e+02, 1.462177e+03, -1.891709e+03, 1.259258e+03, -3.228384e+02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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

"""US10209488B2/embodiment-10: wide-angle lens, 5 elements, 1.96 mm, f/2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.96 / 2.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.542, 0.25, (1.566, 37.4)),  # 1
    (-1.611, 1.013, None),
    (0.0, 0.002, None),  # 3: stop
    (3.651, 0.746, (1.544, 56)),
    (-1.218, 0.025, None),  # 5
    (2.618, 0.2, (1.639, 23.5)),
    (1.203, 0.482, None),
    (-1.85, 0.686, (1.544, 56)),
    (-0.636, 0.03, None),
    (2.29, 0.447, (1.614, 26)),  # 10
    (0.635, 0.5, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.114, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8912, 2.4892e-01, -1.5343e-01, 9.753e-02, -4.0714e-02, 9.7687e-03, -9.8186e-04, 0.0),
    2: (0.10514, 2.8431e-01, -1.3881e-01, 9.1184e-02, -2.4323e-02, -7.6164e-04, 2.1336e-03, 0.0),
    4: (-63.789, 1.0697e-01, -3.4636e-01, -2.7019e-01, 7.6772e-01, -1.0646e+00, 0.0, 0.0),
    5: (-0.53553, 1.1187e-02, 3.9085e-01, -1.4552e+00, 4.708e-01, 5.1877e-01, 0.0, 0.0),
    6: (-4.3542, -5.0745e-01, 1.2614e+00, -2.5723e+00, 2.695e+00, -1.7863e+00, 6.6915e-01, 0.0),
    7: (-1.7527, -5.1519e-01, 1.1072e+00, -1.6913e+00, 1.5326e+00, -7.0712e-01, 1.2248e-01, 0.0),
    8: (-0.44852, 1.825e-01, -3.183e-02, 1.48e-01, -2.2332e-01, 1.2539e-01, -2.8488e-02, 1.8139e-03),
    9: (-1.7954, 2.5252e-01, -6.043e-01, 9.1624e-01, -5.8132e-01, 1.5246e-01, -8.054e-03, -1.8544e-03),
    10: (-90.0, -3.0886e-02, -3.4183e-01, 5.5624e-01, -4.7374e-01, 2.2415e-01, -5.3897e-02, 5.0951e-03),
    11: (-5.589, -1.3847e-01, 9.0032e-02, -4.1461e-02, 1.2215e-02, -2.2357e-03, 2.2888e-04, -1.0012e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

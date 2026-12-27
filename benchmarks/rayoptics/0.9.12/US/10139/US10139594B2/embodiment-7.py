"""US10139594B2/embodiment-7: camera lens, 4 elements, 10.09 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.09 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.695, None),  # 1: stop
    (2.594, 1.531, (1.544, 56)),
    (-70.682, 0.229, None),
    (-5.73, 1.728, (1.607, 26.6)),
    (16.486, 0.542, None),  # 5
    (-12.97, 1.204, (1.66, 20.4)),
    (-5.628, 0.433, None),
    (-3.055, 0.43, (1.634, 23.8)),
    (-6.13, 0.595, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 3.163, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.16798, -3.4096e-03, 1.1663e-03, -2.0145e-03, 1.1707e-03, -4.4302e-04, 1.0777e-04, -1.1676e-05),
    3: (-89.745, -5.6502e-03, -7.6076e-04, -4.6823e-04, 1.6065e-03, 5.7443e-04, -1.907e-04, 0.0),
    4: (8.9938, 1.238e-02, -1.3443e-03, 3.1465e-03, 1.8021e-03, -4.2952e-04, 1.9949e-05, 0.0),
    5: (87.695, -5.0516e-03, 2.9221e-03, 9.5752e-04, -2.4377e-04, 3.5021e-04, 0.0, 0.0),
    6: (-90.005, -6.501e-02, 5.2741e-04, -1.6566e-02, 1.5517e-02, -7.108e-03, 1.3753e-03, 0.0),
    7: (-5.6432, -3.3529e-02, 7.7618e-03, -6.328e-04, 2.4406e-04, -1.5516e-04, 2.4113e-05, 0.0),
    8: (-0.46108, 3.5288e-02, 1.9292e-02, -9.1022e-03, 1.9283e-03, -2.3994e-04, 1.7487e-05, -5.7635e-07),
    9: (-2.7457, 2.8294e-02, 7.9456e-03, -5.3639e-03, 1.5306e-03, -2.5427e-04, 2.3228e-05, -8.8194e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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

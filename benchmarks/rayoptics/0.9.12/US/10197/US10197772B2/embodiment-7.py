"""US10197772B2/embodiment-7: camera lens, 5 elements, 6 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.966, 1.0, (1.603, 60.7)),  # 1
    (4.425, 3.269, None),
    (-2.23, 1.021, (1.639, 23.5)),
    (-3.724, 0.08, None),
    (9.703, 2.928, (1.809, 45.6)),  # 5
    (-14.482, -0.164, None),
    (0.0, 2.983, None),  # 7: stop
    (5.239, 3.416, (1.534, 55.9)),
    (-3.153, 0.145, None),
    (-2.487, 1.152, (1.639, 23.5)),  # 10
    (-10.037, 2.0, None),
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.928, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.77524, 8.7774e-03, 0.0, 0.0, 0.0),
    4: (-0.98799, 5.2125e-03, 0.0, 0.0, 0.0),
    8: (-0.44722, 1.3335e-04, -6.9815e-05, 7.7936e-06, -9.8476e-07),
    9: (-2.8594, 3.2112e-03, -3.5269e-04, 1.2013e-05, 0.0),
    10: (-3.0839, 4.8022e-03, -5.2529e-04, 2.8477e-05, 0.0),
    11: (-49.262, 5.9725e-03, -2.484e-04, 9.3492e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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

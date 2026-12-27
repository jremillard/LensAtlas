"""US10520704B2/embodiment-4: camera lens, 6 elements, 6.23 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.23 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-7.634, 4.333, (1.804, 46.5)),  # 1
    (-14.929, 0.579, None),
    (-3.844, 1.2, (1.639, 23.5)),
    (-7.229, 0.08, None),
    (37.314, 2.265, (1.804, 46.5)),  # 5
    (-9.676, -0.381, None),
    (0.0, 0.461, None),  # 7: stop
    (4.221, 1.029, (1.534, 55.9)),
    (5.218, 2.368, None),
    (0.0, 1.124, None),  # 10
    (5.903, 2.651, (1.534, 55.9)),
    (-5.243, 0.333, None),
    (-2.257, 0.874, (1.639, 23.5)),
    (-5.135, 2.0, None),
    (0.0, 0.55, (1.517, 64.2)),  # 15
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.841, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.3667, 2.389e-03, -5.325e-05, 0.0, 0.0),
    4: (-0.4256, 5.3873e-03, -7.1722e-05, 0.0, 0.0),
    8: (-0.63512, -3.4429e-03, 6.0452e-05, 0.0, 0.0),
    9: (-1.0094, -5.5602e-03, 1.2393e-04, 0.0, 0.0),
    11: (0.29724, -1.5767e-03, -1.0881e-04, -1.1188e-05, 1.1338e-06),
    12: (-10.384, -1.1726e-02, 1.1269e-03, -2.3371e-05, -1.7588e-06),
    13: (-2.4482, 6.7368e-03, -1.0612e-03, 1.1214e-04, -6.0532e-06),
    14: (-5.8046, 1.6056e-02, -1.3994e-03, 3.8441e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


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

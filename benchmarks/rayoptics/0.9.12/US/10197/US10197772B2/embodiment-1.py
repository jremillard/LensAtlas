"""US10197772B2/embodiment-1: camera lens, 5 elements, 5.19 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.19 / 1.68

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.278, 1.0, (1.603, 60.7)),  # 1
    (4.848, 8.015, None),
    (-3.912, 1.531, (1.534, 55.9)),
    (-3.804, 0.333, None),
    (0.0, -0.253, None),  # 5: stop
    (11.276, 2.015, (1.603, 60.7)),
    (-63.882, 2.612, None),
    (8.109, 3.306, (1.534, 55.9)),
    (-2.537, 0.166, None),
    (-2.068, 1.172, (1.639, 23.5)),  # 10
    (-7.651, 2.0, None),
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 2.856, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.29378, 2.594e-03, 1.4973e-04, 0.0, 0.0),
    4: (-0.91087, 1.3391e-03, 5.5625e-05, 0.0, 0.0),
    8: (2.189, 3.0694e-03, -2.0427e-04, 1.1181e-05, -8.0367e-07),
    9: (-6.8122, 6.4202e-04, -1.8832e-04, 1.4197e-05, -4.7856e-07),
    10: (-5.187, 1.9672e-03, -1.9953e-05, 1.6046e-06, 2.2399e-07),
    11: (-41.064, 6.5788e-03, -4.5596e-05, 3.2842e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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

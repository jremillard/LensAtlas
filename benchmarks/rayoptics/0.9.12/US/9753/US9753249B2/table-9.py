"""US9753249B2/table-9: camera lens, 6 elements, 8.21 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 8.21 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.9, 2.58, (1.603, 38)),  # 1
    (4.461, 0.552, None),
    (6.795, 2.231, (1.804, 46.6)),
    (12.428, 0.611, None),
    (0.0, -0.461, None),  # 5: stop
    (5.08, 0.82, (1.804, 46.6)),
    (4.991, 1.175, None),
    (-4.656, 2.6, (1.741, 52.6)),
    (-4.991, 0.1, None),
    (7.255, 3.278, (1.804, 46.6)),  # 10
    (-6.801, 0.253, None),
    (-4.309, 3.8, (1.66, 20.4)),
    (-35.466, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.465, None),
]

ASPHERES = {  # surface: K, A4, A6
    6: (-0.46982, 8.6744e-04, 1.5344e-04),
    7: (0.49412, -2.0451e-04, 2.2357e-04),
    10: (-1.1841, -2.3287e-05, -1.2097e-05),
    11: (-2.7054, 2.4485e-04, -1.9518e-05),
    12: (-3.0583, 1.4356e-03, -4.0032e-05),
    13: (1.7345, 3.5885e-03, -4.1211e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

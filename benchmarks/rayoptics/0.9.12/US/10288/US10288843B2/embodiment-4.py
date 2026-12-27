"""US10288843B2/embodiment-4: camera lens, 5 elements, 2.804 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.804 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.6619718, 5.124, (2.001, 29.13)),  # 1
    (9.733754398, 4.21, None),
    (-105.7888316, 1.478, (1.618, 49.82)),
    (6.847276186, 2.421, None),
    (38.05852173, 24.196, (1.661, 20.4)),  # 5
    (-22.1083894, 0.346, None),
    (0.0, -0.296, None),  # 7: stop
    (4.344989043, 4.4, (1.497, 81.61)),
    (-7.012046028, 0.05, None),
    (-14.29228301, 0.3, (1.661, 20.4)),  # 10
    (12.81036036, 1.0, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 5.921, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-15.79518, -2.183175e-05, -1.78343e-07, -6.399949e-09, 5.123026e-10),
    6: (-14.94154, -1.844424e-05, 8.505837e-06, 4.182709e-06, 1.065652e-07),
    10: (20.28769, -3.421904e-03, 4.384853e-04, -4.955045e-05, 2.587485e-06),
    11: (-44.91375, 1.618531e-03, 2.530162e-04, -1.699876e-05, 2.289773e-06),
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

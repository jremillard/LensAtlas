"""US10101567B2/embodiment-4: miniature camera lens, 5 elements, 2.614 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.614 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (732.4209328, 7.58, (1.565, 58)),  # 1
    (10.59740388, 8.623, None),
    (-7.754990348, 7.854, (1.565, 58)),
    (38.27610311, 1.459, None),
    (0.0, 0.912, None),  # 5: stop
    (126.2130384, 1.751, (1.565, 58)),
    (-5.609309992, 0.844, None),
    (4.843374568, 3.653, (1.565, 58)),
    (-2.677937745, 0.122, None),
    (-2.043089922, 1.333, (1.661, 20.4)),  # 10
    (-8.659224468, 0.6, None),
    (0.0, 0.5, (1.517, 64.13)),
    (0.0, 2.879, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (43.08762, 4.233482e-05, -6.198719e-08, 1.013191e-11, 3.47524e-14),
    2: (-0.03967819, -6.798687e-05, -3.781381e-07, 3.022557e-08, -3.66273e-10),
    3: (-0.006016415, 1.295846e-03, -8.278292e-06, -7.086512e-08, 3.016557e-09),
    4: (29.07929, 6.345969e-03, 5.133929e-04, -6.49799e-05, 1.334693e-05),
    6: (-20.62468, 2.985971e-03, -2.719183e-04, 1.838259e-05, -4.493029e-07),
    7: (0.3369824, -1.584366e-03, 2.888361e-05, 1.353245e-06, 2.022072e-07),
    8: (-3.939146, 1.596285e-03, -1.837323e-04, 1.292017e-05, -6.577166e-07),
    9: (-2.512646, 1.686349e-03, 1.831776e-04, -4.474363e-05, 2.026401e-06),
    10: (-2.79773, 4.828483e-03, -1.012626e-04, -4.258509e-05, 2.724608e-06),
    11: (-50.0, 1.092722e-02, -2.593882e-04, -3.943501e-05, 2.638425e-06),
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

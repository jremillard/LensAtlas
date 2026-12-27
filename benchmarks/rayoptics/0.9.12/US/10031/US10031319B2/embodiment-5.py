"""US10031319B2/embodiment-5: miniature camera lens, 6 elements, 2.748 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.748 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (301.1005645, 6.269, (1.565, 58)),  # 1
    (5.745752053, 2.723, None),
    (-7.005570118, 5.462, (1.607, 26.6)),
    (-9.60247717, 0.168, None),
    (33.6103138, 10.572, (1.565, 58)),  # 5
    (-5.750317233, 0.626, None),
    (0.0, 0.583, None),  # 7: stop
    (16.70367554, 1.739, (1.565, 58)),
    (-3.174828555, 0.306, None),
    (4.155376012, 0.494, (1.661, 20.4)),  # 10
    (1.603432149, 0.299, None),
    (14.30984853, 3.79, (1.565, 58)),
    (-5.64744044, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.525, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-50.0, -1.31486e-05, -3.368157e-07, 3.136086e-08, -4.570991e-10),
    2: (-2.176461, 1.259804e-03, -1.652464e-05, 2.866786e-06, 6.786929e-09),
    3: (-3.64233, 2.856209e-05, -1.275345e-05, 7.26818e-07, 8.281181e-08),
    4: (-9.521802, 3.01634e-04, 6.088444e-05, -3.856433e-07, 2.38351e-08),
    5: (50.0, 4.718922e-04, 3.89637e-05, 1.349286e-06, -1.195769e-07),
    6: (-8.665822, -1.233495e-03, 2.950482e-04, -2.720709e-05, 7.861083e-07),
    8: (25.91089, 8.275085e-03, -3.162059e-04, 5.164484e-05, -2.673381e-06),
    9: (-12.13131, 4.713512e-03, -1.890321e-04, 7.74684e-05, -7.06937e-06),
    10: (-21.69093, -2.158061e-02, 1.930925e-04, 5.233327e-04, -4.512367e-05),
    11: (-4.504733, -2.440822e-02, 4.584204e-03, 2.340526e-05, -1.934626e-05),
    12: (-49.02239, 1.307025e-02, 1.11152e-03, 8.634561e-06, -2.523925e-05),
    13: (-24.9049, 1.829504e-02, 1.381955e-03, 1.157153e-03, -2.153835e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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

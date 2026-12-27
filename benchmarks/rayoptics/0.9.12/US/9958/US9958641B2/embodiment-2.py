"""US9958641B2/embodiment-2: miniature camera lens, 4 elements, 3.049 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.049 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.849837174, 4.434, (1.53, 55.8)),  # 1
    (3.082824404, 12.633, None),
    (0.0, -0.828, None),  # 3: stop
    (5.751414794, 4.884, (1.565, 58)),
    (-5.564185415, 0.05, None),  # 5
    (6.451923165, 2.05, (1.565, 58)),
    (-7.729181467, 0.078, None),
    (-5.087872701, 2.536, (1.661, 20.4)),
    (18.16482235, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),  # 10
    (0.0, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.2239375, 4.110823e-05, -2.37243e-06, 7.277639e-08, -9.700335e-10),
    2: (-0.9997749, 2.864488e-03, 5.856089e-05, 9.256187e-07, 4.529687e-07),
    4: (0.009665902, -7.339949e-04, -4.437352e-05, 1.371918e-06, -1.270303e-07),
    5: (-2.743608, 3.925685e-04, -6.388903e-05, 3.504802e-06, -5.082157e-08),
    6: (-5.533981, 3.754725e-04, -2.271689e-04, -9.137401e-06, 1.212839e-06),
    7: (-0.6476812, -1.64918e-03, 6.186752e-05, -7.840983e-06, 5.352954e-07),
    8: (-9.687854, 2.44568e-03, -3.169853e-04, 1.253882e-05, -4.006837e-07),
    9: (26.01692, 1.573966e-02, -5.828513e-04, -1.2516e-04, 6.362923e-06),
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

"""US9753259B2/embodiment-7: camera lens, 6 elements, 3.734 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.734 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.83945, 0.57735, (1.56384, 60.7)),  # 1
    (2.52696, 1.482023, None),
    (9.12695, 3.276371, (1.65, 21.4)),
    (12.81628, 0.049817, None),
    (0.0, 0.4, None),  # 5: stop
    (13.78383, 1.259894, (2.001, 29.13)),
    (-3.79913, 0.166918, None),
    (-3.45617, 0.3, (1.65, 21.4)),
    (4.61165, 0.107861, None),
    (6.40049, 1.72256, (1.565, 58)),  # 10
    (-4.0469, 0.05, None),
    (-10.8812, 0.646965, (1.497, 81.61)),
    (-5.66991, 0.7, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 4.410239, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (5.421186, 7.44705e-04, 1.31143e-04, -7.419e-06, 1.61914e-06),
    4: (34.081963, 7.2419e-03, -2.40196e-03, 2.98968e-03, -1.06068e-03),
    8: (-0.130464, -2.18182e-05, 2.84075e-04, 1.655e-04, 6.05544e-06),
    9: (-2.829009, -1.61987e-03, -4.35256e-05, 3.73337e-05, -2.34181e-06),
    10: (-1.354227, -6.88071e-04, 3.20238e-04, 5.74429e-06, 8.38341e-07),
    11: (-0.7875, 9.61923e-04, 3.06516e-04, -4.07384e-06, 1.36567e-05),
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

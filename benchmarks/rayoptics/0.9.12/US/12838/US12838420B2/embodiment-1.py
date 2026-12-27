"""US12838420B2/embodiment-1: wide-angle lens, 3 elements, 0.51 mm, f/3.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 15.0
STOP = 5
EPD = 0.51 / 3.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2, (1.517, 64.2)),  # 1
    (0.0, 0.01, (1.485, 53.2)),
    (0.0, 0.162, (1.51, 63.4)),
    (0.3735, 0.368, None),
    (0.0, 0.071, None),  # 5: stop
    (0.3599, 0.315, (1.54, 59.7)),
    (-0.2606, 0.118, None),
    (-0.332, 0.255, (1.697, 16.3)),
    (0.0, 0.01, (1.485, 53.2)),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.01, (1.485, 53.2)),
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.069, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.705045, 6.1294e+00, 1.19e+01, 2.6931e+02, 1.5664e+03, 1.8653e+04, 0.0),
    6: (-0.0496304, -5.2848e+00, 1.3276e+02, -4.3633e+03, 6.7543e+04, -4.5985e+05, 0.0),
    7: (-0.423889, 1.4995e+01, -9.6878e+01, 3.8553e+03, -1.0682e+05, 1.3028e+06, -6.0425e+06),
    8: (-0.438008, 1.2919e+01, -2.5127e+02, 4.8031e+03, -1.6958e+05, 3.2969e+06, -3.2058e+07),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

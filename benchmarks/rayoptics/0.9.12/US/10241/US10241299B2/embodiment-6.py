"""US10241299B2/embodiment-6: miniature camera lens, 4 elements, 1.322 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 1.322 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.910134564, 0.297, (1.535, 56.05)),  # 1: stop
    (-2.234704553, 0.146, None),
    (-0.911923961, 0.264, (1.535, 56.05)),
    (-0.494882008, 0.068, None),
    (-0.316713012, 0.181, (1.636, 23.89)),  # 5
    (-0.449582937, 0.03, None),
    (0.470694691, 0.211, (1.544, 56.09)),
    (0.314038592, 0.123, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.31, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.266469, -5.130804e-01, -4.017185e+00, 1.601752e+02, -3.980061e+03, 4.457354e+04, -2.631628e+05, 6.368479e+05),
    2: (24.95254, -8.945288e-01, -1.875099e+00, -1.180297e+02, 2.709061e+03, -2.206555e+04, 6.78204e+04, -2.84272e+04),
    3: (2.717976, -1.39824e+00, 2.428942e+01, -6.215338e+02, 1.051518e+04, -8.289563e+04, 3.17433e+05, -4.659187e+05),
    4: (-4.008969, -1.221317e+00, -3.420122e+01, 6.420384e+02, -5.621817e+03, 3.089865e+04, -1.025962e+05, 1.522332e+05),
    5: (-6.300607, -4.227344e+00, 3.547631e+01, -1.183421e+02, -1.606236e+01, 6.402369e+02, -1.041974e+03, 1.119349e+03),
    6: (-1.057859, 2.969829e+00, -1.556892e+01, 1.260285e+02, -5.044403e+02, 2.609659e+02, 3.703562e+03, -6.938851e+03),
    7: (-9.87546, -4.061699e+00, 1.986941e+01, -6.432516e+01, 4.734763e+01, 4.385064e+02, -1.672881e+03, 1.869852e+03),
    8: (-4.690981, -2.447153e+00, 1.109978e+01, -3.827027e+01, 8.621683e+01, -1.24044e+02, 1.00803e+02, -3.577061e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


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

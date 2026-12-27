"""US9897782B1/embodiment-3: wide-angle lens, 6 elements, 1.926 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 6
EPD = 1.926 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (3.512, 0.994, (1.535, 56)),
    (1.119, 1.542, None),
    (8.624, 1.103, (1.635, 23.9)),
    (-17.497, 0.339, None),  # 5
    (0.0, 0.049, None),  # 6: stop
    (2.211, 0.756, (1.535, 56)),
    (-1.958, 0.06, None),
    (-12.887, 0.495, (1.635, 23.9)),
    (1.685, 0.099, None),  # 10
    (3.057, 1.203, (1.535, 56)),
    (-1.639, 0.258, None),
    (7.299, 0.812, (1.635, 23.9)),
    (1.737, 0.84, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.9163, 2.4159e-03, 2.3993e-04, 9.9379e-06, 2.2699e-07),
    3: (-0.77953, 7.0235e-03, 4.6891e-03, 1.1259e-03, 6.3104e-05),
    4: (-33.71, -2.7294e-02, -1.3828e-02, 6.6798e-03, -7.2415e-04),
    5: (150.34, -5.5356e-02, 1.7119e-02, 4.8262e-03, -1.5059e-03),
    7: (-3.5854, -4.0946e-03, -1.7559e-03, -1.5046e-02, -4.4192e-02),
    8: (1.5027, 9.736e-02, -1.1997e-01, 3.6285e-02, -1.5209e-02),
    9: (103.86, -1.0592e-01, 8.5799e-02, -1.6145e-01, 9.7064e-02),
    10: (-9.1221, 1.8016e-02, 1.0094e-03, 1.1309e-03, 2.7044e-04),
    11: (-1.0687, -6.6417e-03, 1.3542e-02, -4.3853e-03, 1.211e-03),
    12: (-2.8101, 1.7645e-02, 2.9788e-03, -8.6737e-03, 4.0752e-03),
    13: (-181.93, -4.6053e-02, -1.5228e-02, 2.925e-03, -2.1968e-03),
    14: (-8.6632, -4.0609e-02, 4.2452e-03, -1.1019e-03, 9.2207e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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

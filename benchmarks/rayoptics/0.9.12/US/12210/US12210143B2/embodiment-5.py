"""US12210143B2/embodiment-5: zoom lens, 5 elements, 9.7 to 14.49 mm, f/2.95 to 4.23. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d7, d11
    1: (9.7, 2.95, 3.167, 4.458, 1.09),
    2: (14.49, 4.23, 1.075, 0.05, 7.59),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-12.2103, -1.38731e-03, -2.43603e-04, -1.14746e-04, 3.11121e-05, -4.1187e-06, 3.13554e-07, -1.01313e-08, 0.0),
    2: (99.0, 8.86289e-03, -4.0566e-03, 9.22432e-05, 1.46939e-04, -3.24398e-05, 3.31848e-06, -1.73265e-07, 3.6959e-09),
    3: (2.20286, 2.19075e-02, -7.98207e-03, 1.65412e-03, -4.22224e-04, 9.84309e-05, -1.31362e-05, 7.67382e-07, -9.90561e-09),
    4: (-0.496738, 1.62054e-02, -5.91768e-03, 2.08999e-03, -1.03485e-03, 3.51566e-04, -6.29155e-05, 4.4544e-06, 0.0),
    8: (-25.0913, 1.05561e-02, -1.80418e-03, 5.16608e-04, -1.2293e-04, 1.28798e-05, -4.66719e-07, 0.0, 0.0),
    9: (-14.238, 7.71608e-03, 1.5016e-02, -6.95114e-03, 1.75543e-03, -2.48891e-04, 1.42197e-05, 0.0, 0.0),
    10: (0.778432, -5.28126e-02, 4.38757e-02, -2.22421e-02, 7.14817e-03, -1.42374e-03, 1.63351e-04, -8.43027e-06, 0.0),
    11: (-6.34345, -3.31361e-03, 1.0149e-02, -9.02586e-03, 4.11129e-03, -1.07841e-03, 1.57944e-04, -9.74716e-06, 0.0),
}  # fmt: skip


def rows(d4, d7, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (12.7693, 1.8, (1.545, 56.1)),  # 1
        (-211.4165, 0.643, None),
        (8.9657, 1.0, (1.614, 25.6)),
        (4.2422, d4, None),
        (0.0, 0.286, None),  # 5: stop
        (11.9174, 1.849, (1.804, 46.5)),
        (-11.9174, d7, None),
        (6.4529, 1.5, (1.669, 19.5)),
        (3.609, 0.176, None),
        (3.6029, 0.72, (1.534, 56)),  # 10
        (3.3972, d11, None),
        (0.0, 0.21, (1.517, 64.2)),
        (0.0, 0.6, None),
    ]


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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
for number, front in ELEMENTS.items():
    radius, thickness, _ = table[front]  # the rear surface, with air behind it
    pair = [table[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

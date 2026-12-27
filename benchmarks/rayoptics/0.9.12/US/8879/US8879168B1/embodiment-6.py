"""US8879168B1/embodiment-6: miniature camera lens, 4 elements, 1.24 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.24 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.012, None),  # 1: stop
    (2.051, 0.405, (1.544, 55.9)),
    (-0.748, 0.057, None),
    (-2.316, 0.18, (1.634, 23.8)),
    (4.518, 0.117, None),  # 5
    (-0.61, 0.4, (1.544, 55.9)),
    (-0.396, 0.05, None),
    (0.865, 0.263, (1.65, 21.4)),
    (0.44, 0.35, None),
    (0.0, 0.145, (1.517, 64.2)),  # 10
    (0.0, 0.145, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.034, -6.8367e-01, -3.6059e+00, 1.819e+01, -5.2547e+02, 0.0, 0.0, 0.0),
    3: (-22.871, -8.5271e+00, 5.9e+01, -2.7152e+02, 4.0324e+02, 0.0, 0.0, 0.0),
    4: (-36.193, -4.9048e+00, -1.0645e+01, 3.965e+02, -2.9427e+03, 7.2078e+03, 1.4279e-06, 0.0),
    5: (-3.6316, -2.3696e+00, 1.0537e+01, -5.0223e+01, 9.1365e+01, 0.0, 0.0, 0.0),
    6: (-1.8155, -1.191e+00, 3.072e+01, -2.3938e+02, 1.0917e+03, -2.6764e+03, 3.2578e+03, -1.5259e+03),
    7: (-1.447, -9.5195e-01, 1.0847e+01, -6.8035e+01, 2.5918e+02, -4.0464e+02, 2.1115e+02, 0.0),
    8: (-18.86, 5.4425e-01, -8.6384e+00, 3.635e+01, -8.3214e+01, 9.8023e+01, -5.6062e+01, 1.2328e+01),
    9: (-3.5665, -1.2959e+00, 3.1408e+00, -4.8923e+00, 4.0416e+00, -1.709e+00, 3.5197e-01, -2.8045e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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

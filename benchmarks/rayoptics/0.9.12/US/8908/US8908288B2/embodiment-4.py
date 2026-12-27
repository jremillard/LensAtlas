"""US8908288B2/embodiment-4: miniature camera lens, 5 elements, 1.57 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.57 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.661, 0.284, (1.634, 23.8)),  # 1
    (1.589, 0.179, None),
    (0.0, -0.034, None),  # 3: stop
    (1.952, 0.364, (1.544, 55.9)),
    (-2.824, 0.098, None),  # 5
    (-3.918, 0.25, (1.634, 23.8)),
    (2.642, 0.069, None),
    (-2.533, 0.549, (1.544, 55.9)),
    (-0.517, 0.03, None),
    (0.816, 0.3, (1.544, 55.9)),  # 10
    (0.429, 0.325, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.05, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.056, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.35607, 3.4174e-01, 5.4835e-01, -3.2235e+00, 1.0783e+01, -1.4646e+01, 0.0, 0.0),
    2: (-0.62394, 1.2006e+00, -2.5302e+00, 2.8561e+01, -9.8576e+01, 1.1732e+02, 0.0, 0.0),
    4: (4.449, 3.3699e-01, -1.1759e+00, 5.6016e+00, -4.5449e+01, 0.0, 0.0, 0.0),
    5: (-12.457, -1.5347e+00, 1.2582e+00, -1.521e+01, 4.6404e+01, 0.0, 0.0, 0.0),
    6: (-23.986, -2.9861e+00, 4.436e+00, -4.1258e+01, 2.0111e+02, -1.9307e+02, 0.0, 0.0),
    7: (-24.906, -8.9876e-01, 1.7342e+00, -3.5633e+00, 0.0, 0.0, 0.0, 0.0),
    8: (13.867, 9.6474e-01, -3.45e+00, 1.4587e+01, -5.129e+01, 1.1445e+02, -1.4164e+02, 7.5251e+01),
    9: (-1.767, -3.3465e-01, -3.0967e-01, 2.2003e+00, -4.3985e+00, 5.1679e+00, 1.6858e+01, -2.5701e+01),
    10: (-2.3538, -1.4309e+00, 2.518e+00, -3.7173e+00, 3.6844e+00, -2.2191e+00, 8.46e-01, -1.7262e-01),
    11: (-3.1282, -8.4952e-01, 1.5085e+00, -2.1054e+00, 1.8795e+00, -1.0183e+00, 3.0282e-01, -3.7671e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

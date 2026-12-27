"""US8395853B2/table-10: miniature camera lens, 5 elements, 2.91 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.91 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.079129, 1.047, (1.544, 55.9)),  # 1
    (1.334109, 3.382, None),
    (0.0, 0.128, None),  # 3: stop
    (48.069221, 0.735, (1.53, 55.8)),
    (-4.151257, 0.42, None),  # 5
    (4.21458, 3.196, (1.729, 54.5)),
    (-3.48806, 0.112, None),
    (-3.859727, 0.401, (1.847, 23.8)),
    (4.649684, 0.483, None),
    (2.564791, 0.958, (1.53, 55.8)),  # 10
    (64.50927, 1.2, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.516, 64.1)),
    (0.0, 0.402, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.68209, 8.93399e-03, -1.53209e-03, 9.62717e-05, -3.6777e-06, 0.0),
    2: (-2.15316, 1.02117e-01, -2.12956e-02, 8.2118e-03, -1.75543e-03, 6.19459e-05),
    4: (0.0, 5.26464e-03, 1.52809e-03, -2.35704e-03, 1.59802e-04, 0.0),
    5: (-6.07386, -1.00716e-02, 5.40596e-04, -1.6703e-03, 1.57886e-04, 0.0),
    6: (-0.80105, -1.91955e-03, -8.34906e-04, -1.65457e-04, 0.0, 0.0),
    7: (-0.00253538, 1.45083e-04, 2.76626e-04, -4.65162e-04, 7.3612e-05, 0.0),
    8: (0.0199546, 8.8011e-04, -9.02972e-04, 3.17479e-04, -9.35615e-06, 0.0),
    9: (0.0, -6.07285e-03, 1.19402e-03, -2.98351e-04, 1.00341e-04, 0.0),
    10: (-7.38713, 2.33066e-02, -3.41982e-03, 5.34943e-04, -5.71907e-05, 0.0),
    11: (-1.0, 5.22521e-03, 7.22062e-03, -1.19653e-03, 4.26826e-05, 0.0),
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

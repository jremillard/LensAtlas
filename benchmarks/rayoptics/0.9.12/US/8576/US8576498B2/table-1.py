"""US8576498B2/table-1: miniature camera lens, 5 elements, 4.16 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.16 / 3.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.713567, 0.567, (1.501, 56.4)),  # 1
    (-25.930948, 0.089, None),
    (0.0, 0.0, None),  # 3: stop
    (3.729398, 0.345, (1.634, 23.8)),
    (1.539135, 0.249, None),  # 5
    (-7.090384, 0.947, (1.53, 55.8)),
    (-1.775592, 0.308, None),
    (100.0, 0.3, (1.634, 23.8)),
    (160.236834, 0.576, None),
    (10.289682, 0.719, (1.535, 56.3)),  # 10
    (1.735935, 0.405, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.38, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.904069, 8.57356e-03, 2.08151e-02, -1.64952e-02, 4.17866e-02, -1.53887e-02, 0.0, 0.0),
    2: (20.0, 3.14879e-02, 4.83939e-02, -2.79857e-02, -1.61557e-01, 1.78708e-01, 0.0, 0.0),
    4: (-6.76401, -1.33083e-01, 1.09647e-01, -2.52001e-01, 9.79423e-02, 6.82109e-02, 0.0, 0.0),
    5: (0.140445, -1.6638e-01, 9.27633e-02, -9.45802e-02, -7.84081e-02, 2.17772e-01, 0.0, 0.0),
    6: (14.0884, -7.29051e-02, -2.22736e-01, 6.33991e-01, -1.60572e+00, 1.09256e+00, 0.0, 0.0),
    7: (-1.34202, -1.28004e-01, -4.62429e-02, 1.77378e-02, 2.89116e-03, -3.02972e-02, 0.0, 0.0),
    8: (-100.0, -3.10278e-02, -6.90559e-02, 7.79599e-02, -2.02773e-02, -1.2108e-02, 6.54156e-03, 0.0),
    9: (100.0, -1.50569e-02, -3.78177e-02, 7.14367e-02, -4.66e-02, 1.2413e-02, -6.52488e-04, 0.0),
    10: (0.850521, -2.72257e-01, 6.26001e-02, 1.25585e-02, -9.07807e-03, -3.42448e-03, 6.53605e-06, 1.64052e-04),
    11: (-7.15144, -1.14728e-01, 3.842e-02, -9.14179e-03, 7.12124e-04, 5.76463e-05, -1.98624e-05, 1.43258e-06),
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

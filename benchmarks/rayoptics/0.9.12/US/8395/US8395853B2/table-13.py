"""US8395853B2/table-13: miniature camera lens, 5 elements, 3 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.091918, 0.685, (1.544, 55.9)),  # 1
    (0.893579, 1.124, None),
    (0.0, 0.076, None),  # 3: stop
    (16.830887, 1.1, (1.678, 55.2)),
    (-4.871057, 0.101, None),  # 5
    (2.454296, 1.354, (1.729, 54.5)),
    (-2.977992, 0.111, None),
    (-2.430212, 0.3, (1.762, 26.6)),
    (4.231951, 0.38, None),
    (2.47735, 0.81, (1.53, 55.8)),  # 10
    (87.260035, 1.0, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.516, 64.1)),
    (0.0, 0.433, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.87462, 1.63453e-02, -6.47352e-03, -2.95764e-03, 5.98237e-04, 0.0),
    2: (-1.16701, 1.78358e-01, 1.75351e-02, 2.15853e-02, 1.78723e-02, -3.57204e-02),
    4: (0.0, 4.69817e-02, 1.08041e-02, 4.32578e-03, -4.0188e-03, 0.0),
    5: (-8.3082, -6.83777e-03, 4.73319e-04, 4.58649e-03, 2.3805e-03, 0.0),
    6: (-0.575605, -7.98962e-04, 1.38693e-03, 3.8428e-05, 0.0, 0.0),
    7: (-0.401806, 1.20292e-03, 6.26566e-03, -1.26259e-03, 6.20772e-04, 0.0),
    8: (-1.45232, 7.0022e-03, -1.17347e-03, 2.78446e-03, -7.47638e-05, 0.0),
    9: (2.88575, -2.29118e-03, 1.5119e-02, -2.93398e-03, 3.16798e-04, 0.0),
    10: (-6.72278, 3.15169e-02, -1.08048e-03, 6.08612e-04, -3.24022e-05, 0.0),
    11: (-1.0, 5.25561e-02, 1.6774e-03, -1.22694e-03, 3.33238e-04, 0.0),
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

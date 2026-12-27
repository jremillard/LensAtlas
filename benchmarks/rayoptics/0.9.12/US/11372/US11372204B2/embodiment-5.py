"""US11372204B2/embodiment-5: miniature camera lens, 6 elements, 6.49 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.49 / 2.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.678, None),  # 1: stop
    (1.53, 1.01, (1.545, 56.1)),
    (-34.483, 0.037, None),
    (-5.726, 0.22, (1.671, 19.5)),
    (23.056, 0.243, None),  # 5
    (0.0, 0.12, None),
    (41.918, 0.288, (1.614, 26)),
    (5.672, 0.443, None),
    (26.298, 0.242, (1.671, 19.5)),
    (-54.712, 0.038, None),  # 10
    (-4.582, 0.22, (1.544, 56)),
    (-23.965, 0.062, None),
    (0.0, 1.292, None),
    (-3.065, 0.689, (1.534, 55.9)),
    (-15.796, 0.2, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.377, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.28688, 3.3299e-03, 8.6044e-03, -5.9891e-03, 3.1111e-03, -1.1177e-03, 0.0, 0.0, 0.0),
    3: (90.0, 4.7693e-02, 1.3114e-03, -4.4109e-02, 3.3761e-02, -8.649e-03, 0.0, 0.0, 0.0),
    4: (-82.273, 1.2079e-01, -2.8014e-02, 4.5799e-03, 1.6991e-02, -1.169e-02, 0.0, 0.0, 0.0),
    5: (-88.135, 1.8393e-01, -1.2356e-01, 4.8212e-01, -8.4396e-01, 9.3727e-01, -3.993e-01, 0.0, 0.0),
    7: (90.0, 2.4101e-03, 2.9633e-02, 2.5267e-01, -3.6356e-01, 2.9633e-01, -9.3552e-02, 0.0, 0.0),
    8: (25.306, -8.1633e-02, 4.2138e-02, 1.523e-01, -3.0596e-01, 2.5854e-01, -8.1737e-02, 0.0, 0.0),
    9: (-15.64, -3.2735e-01, 8.7255e-01, -5.1441e+00, 1.4782e+01, -2.3137e+01, 1.8021e+01, -5.3931e+00, 0.0),
    10: (-70.095, -6.4765e-01, 1.8916e+00, -4.7064e+00, 7.6945e+00, -8.7239e+00, 5.795e+00, -1.5556e+00, 0.0),
    11: (-5.8012, -5.1951e-01, 1.991e+00, -3.0119e+00, 7.6936e-01, 2.1464e+00, -1.9759e+00, 5.0968e-01, 0.0),
    12: (-90.0, 1.7287e-02, 4.1976e-01, -1.0349e+00, 1.1361e+00, -6.7823e-01, 2.1448e-01, -2.8385e-02, 0.0),
    14: (-11.936, -1.0601e-01, 9.8051e-02, -4.9694e-02, 1.4744e-02, -2.0737e-03, -9.9228e-06, 3.7273e-05, -3.0929e-06),
    15: (-90.0, -1.3196e-01, 9.364e-02, -4.829e-02, 1.7231e-02, -4.2681e-03, 6.8777e-04, -6.2934e-05, 2.4336e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 14}  # number: front surface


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

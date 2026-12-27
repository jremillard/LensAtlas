"""US9482844B2/embodiment-4: miniature camera lens, 5 elements, 3.54 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.54 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.295, None),  # 1: stop
    (1.379, 0.578, (1.544, 55.9)),
    (7.884, 0.056, None),
    (7.11, 0.21, (1.639, 23.5)),
    (2.484, 0.362, None),  # 5
    (11.995, 0.221, (1.639, 23.5)),
    (9.244, 0.269, None),
    (-4.442, 0.634, (1.544, 55.9)),
    (-1.152, 0.647, None),
    (-5.231, 0.3, (1.544, 55.9)),  # 10
    (1.703, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.235, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.7907, 1.8401e-01, -1.1637e-01, 4.2093e-01, -1.1588e+00, 1.6321e+00, -9.0736e-01, 0.0),
    3: (-99.0, -2.4812e-01, 5.3488e-01, 4.1687e-02, -1.7963e+00, 2.177e+00, -9.448e-01, 0.0),
    4: (-65.559, -4.1922e-01, 1.3387e+00, -1.712e+00, 7.2031e-01, -6.5375e-02, 0.0, 0.0),
    5: (-11.867, -1.2021e-01, 7.8242e-01, -9.6495e-01, 5.09e-01, 3.9254e-02, 0.0, 0.0),
    6: (-54.869, -3.8487e-01, 1.1435e-01, -1.7623e-01, 3.1621e-01, -5.6217e-02, 0.0, 0.0),
    7: (-99.0, -2.7814e-01, 9.0689e-02, -6.2309e-02, 7.6525e-02, 0.0, 0.0, 0.0),
    8: (3.709, -3.7294e-03, 1.0888e-01, -6.3506e-02, 1.683e-02, -2.0858e-03, 0.0, 0.0),
    9: (-2.6324, -5.504e-02, 2.2874e-02, 1.0025e-01, -7.4105e-02, 2.0243e-02, -2.2321e-03, 5.1274e-05),
    10: (3.4727, -2.1252e-01, 2.3571e-01, -1.6415e-01, 6.8454e-02, -1.5894e-02, 1.9128e-03, -9.3461e-05),
    11: (-12.377, -1.1298e-01, 7.7403e-02, -3.8424e-02, 1.1383e-02, -1.9876e-03, 1.8852e-04, -7.3872e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
# From surface 11, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[10:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

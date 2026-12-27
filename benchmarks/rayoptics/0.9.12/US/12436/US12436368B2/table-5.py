"""US12436368B2/table-5: miniature camera lens, 7 elements, 1.909 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.909 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.484, 0.8, (1.776, 49.6)),  # 1
    (3.5, 2.151, None),
    (-9.356, 0.8, (1.539, 56)),
    (3.789, 0.995, None),
    (-13.763, 1.386, (1.778, 23.9)),  # 5
    (-5.073, 0.825, None),
    (0.0, 0.265, None),  # 7: stop
    (-8.489, 1.744, (1.539, 56)),
    (-3.049, 0.11, None),
    (4.42, 1.937, (1.537, 56.1)),  # 10
    (-3.848, 0.18, None),
    (-4.019, 0.8, (1.668, 20.4)),
    (5.278, 0.548, None),
    (5.006, 2.109, (1.539, 56)),
    (-5.528, 0.6, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.5, 67)),
    (0.0, 0.451, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.678e-02, -2.568e-03, 1.816e-04, -4.561e-06),
    4: (0.0, 2.943e-02, -2.137e-04, 6.929e-04, -2.495e-04),
    5: (0.0, 5.113e-03, 1.697e-03, -2.793e-04, -9.241e-05),
    6: (0.0, 1.178e-02, 6.915e-04, -5.354e-04, 3.816e-05),
    8: (0.0, 1.609e-02, -4.557e-03, 3.441e-04, -1.128e-04),
    9: (0.0, 8.056e-04, 9.917e-05, -1.505e-04, 0.0),
    10: (0.0, -6.867e-03, 7.591e-04, 9.178e-06, 5.503e-07),
    11: (0.0, -1.461e-02, 9.317e-03, -1.92e-03, 1.299e-04),
    12: (0.0, -8.673e-03, 6.743e-03, -1.723e-03, 9.972e-05),
    13: (0.0, 3.555e-03, -1.669e-03, 1.777e-04, -1.017e-05),
    14: (-0.759, -2.713e-03, 3.144e-04, -1.883e-05, -2.17e-06),
    15: (-12.07, -6.829e-03, 1.491e-03, -1.225e-04, 1.677e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

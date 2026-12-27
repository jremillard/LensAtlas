"""US8879173B2/example-5: miniature camera lens, 4 elements, 3.93 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.93 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.266, 0.34, (1.6142, 26)),  # 1
    (1.692, 0.1, None),
    (0.0, 0.05, None),  # 3: stop
    (1.265, 0.45, (1.5247, 56.2)),
    (-15.176, 1.125, None),  # 5
    (-0.546, 0.35, (1.6142, 26)),
    (-1.014, 0.02, None),
    (1.057, 0.86, (1.5247, 56.2)),
    (2.393, 0.28, None),
    (0.0, 0.3, (1.5163, 64.1)),  # 10
    (0.0, 1.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.936e-01, 4.98e-03, 6.27e-02, -9.322e-02, 1.485e-03, 1.773e-01, -1.65e-01),
    2: (-13.55, -1.281e-01, -2.378e-01, 1.123e-01, 3.53e-01, 6.343e-02, -8.706e-01, 3.776e-01),
    4: (-3.15, 3.911e-02, -3.177e-02, -9.195e-03, 6.068e-02, 6.148e-03, 4.211e-02, 1.102e-03),
    5: (-3177.0, 6.514e-02, 3.131e-02, 1.066e-02, -1.007e-01, 8.31e-03, -1.264e-02, 2.171e-01),
    6: (-3.005, -2.496e-01, 1.038e-01, 4.788e-02, -1.152e-02, 1.523e-03, 1.346e-02, -1.747e-02),
    7: (-3.065, -8.891e-02, 2.755e-02, 2.755e-02, 8.117e-03, -2.539e-03, -2.846e-03, 2.33e-04),
    8: (-7.241, -5.166e-03, -1.886e-03, 3.678e-04, 8.219e-05, -3.132e-06, -4.627e-06, 3.669e-07),
    9: (-10.99, -1.009e-02, -9.874e-04, 5.96e-05, 1.283e-05, 2.616e-06, 6.416e-07, -2.415e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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

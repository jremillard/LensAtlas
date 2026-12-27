"""US9316809B2/embodiment-9: miniature camera lens, 4 elements, 2.9 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.9 / 2.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.157, None),  # 1: stop
    (1.249, 0.737, (1.542, 62.9)),
    (-10.372, 0.183, None),
    (-1.12, 0.354, (1.607, 26.6)),
    (-1.064, 0.259, None),  # 5
    (-1.416, 0.47, (1.633, 23.4)),
    (-4.134, 0.079, None),
    (1.191, 0.468, (1.566, 40.2)),
    (0.933, 0.4, None),
    (0.0, 0.175, (1.517, 64.2)),  # 10
    (0.0, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2792, 4.1974e-02, 7.8859e-02, -7.5859e-01, 1.508e+00, -4.2982e-01, -3.9443e+00, 3.1711e+00),
    3: (-90.0, -2.22e-01, -6.3646e-01, 1.3498e+00, -4.0193e+00, 1.058e+01, -1.3758e+01, 6.1682e+00),
    4: (-2.2607, -1.0609e-01, -6.4946e-01, 4.046e+00, -8.3469e+00, 1.1468e+01, -1.0909e+01, 4.734e+00),
    5: (-3.6378, 3.0666e-01, -5.6677e-01, 1.9635e+00, -6.1412e-01, -3.3424e+00, 5.292e+00, -2.282e+00),
    6: (-5.8827, 9.5466e-01, -3.4163e+00, 7.8472e+00, -1.2275e+01, 1.1054e+01, -4.6976e+00, 3.1413e-01),
    7: (-1.0, 1.8918e-01, -2.9602e-01, 4.0334e-01, -4.1264e-01, 2.5861e-01, -8.724e-02, 1.1888e-02),
    8: (-8.4802, -5.9132e-01, 6.8142e-01, -6.2162e-01, 4.4141e-01, -1.9383e-01, 4.4729e-02, -4.134e-03),
    9: (-6.1255, -3.1366e-01, 3.1046e-01, -2.5931e-01, 1.4629e-01, -5.2586e-02, 1.05e-02, -8.5973e-04),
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

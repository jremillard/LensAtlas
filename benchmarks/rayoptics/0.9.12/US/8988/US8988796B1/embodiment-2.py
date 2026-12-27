"""US8988796B1/embodiment-2: wide-angle lens, 4 elements, 1.23 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.23 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.728, 0.217, (1.64, 22)),  # 1
    (1.647, 0.041, None),
    (0.0, 0.02, None),  # 3: stop
    (2.201, 0.685, (1.544, 55.9)),
    (-0.465, 0.138, None),  # 5
    (-0.213, 0.222, (1.634, 23.8)),
    (-0.479, 0.03, None),
    (0.691, 0.43, (1.535, 55.7)),
    (7.112, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.171, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.78611, 2.7433e-01, -1.5466e+00, 4.7455e+01, -6.0092e+02, 4.0961e+03, -1.4631e+04, 2.0715e+04),
    2: (22.256, 3.5449e-01, -2.9377e+01, 6.4129e+02, -3.8207e+03, -1.6432e+05, 3.1882e+06, -1.7563e+07),
    4: (44.287, -1.1581e+00, 8.9406e-01, 4.187e+01, -7.318e+03, 1.329e+05, -1.1481e+06, 3.7732e+06),
    5: (-0.68249, -5.9944e-01, 3.6061e-01, 1.6896e+01, -3.8194e+02, 3.0043e+03, -1.068e+04, 1.3826e+04),
    6: (-1.0107, 3.8803e+00, -4.286e+00, -1.1314e+02, 1.5859e+03, -8.7686e+03, 2.3054e+04, -2.3557e+04),
    7: (-3.0532, -1.7079e+00, 8.7245e+00, -3.7291e+01, 1.7181e+02, -4.8143e+02, 6.7878e+02, -3.6776e+02),
    8: (-0.74231, -1.1152e+00, 2.9613e+00, -9.2058e+00, 1.7048e+01, -1.9563e+01, 1.311e+01, -4.1607e+00),
    9: (22.155, 1.6267e+00, -4.5228e+00, 6.463e+00, -5.873e+00, 3.4083e+00, -1.192e+00, 1.9105e-01),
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

"""US10816779B2/embodiment-4: miniature camera lens, 4 elements, 0.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-28.2493, 0.2, (1.62, 60.5)),  # 1
    (0.4386, 0.4384, None),
    (0.6569, 0.6004, (1.73, 29)),
    (5.4777, 0.2692, None),
    (0.0, 0.0525, None),  # 5: stop
    (-13.9752, 0.2507, (1.73, 29)),
    (-2.3887, 0.0463, None),
    (-8.3817, 0.5735, (1.62, 60.5)),
    (-0.7464, 0.2379, None),
    (0.0, 0.21, (1.52, 64.2)),  # 10
    (0.0, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.2861e-02, -1.753e-02, 3.5737e-03, -2.0234e-04),
    2: (-0.8693, -1.0161e+00, 1.0324e+00, -1.1898e+00, 4.4632e-01),
    3: (-0.9114, -3.2963e-01, -3.1765e-01, 2.3889e-01, -3.8146e-02),
    4: (-8.7634, -2.4141e-01, 6.8635e-01, -1.1795e+00, 6.8117e-01),
    7: (-4.6553, -1.0103e+00, 1.6547e+01, -5.9732e+01, 6.5549e+01),
    8: (-0.8111, -1.8476e+00, 1.441e+01, -3.7633e+01, 3.14e+01),
    9: (0.0311, 2.3278e-01, 1.5256e-01, -1.2404e+00, 4.0794e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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

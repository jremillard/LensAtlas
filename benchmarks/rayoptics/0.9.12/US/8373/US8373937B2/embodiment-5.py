"""US8373937B2/embodiment-5: miniature camera lens, 2 elements, 2.98 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.98 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.85548, 0.684, (1.543, 56.5)),  # 1
    (1.95494, 0.093, None),
    (0.0, 0.52, None),  # 3: stop
    (-1.93634, 0.9, (1.632, 23.4)),
    (-3.8148, 0.33, None),  # 5
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.347, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.22685, 1.95825e-01, 3.04279e-01, -1.90985e-02, -8.31666e-01, 2.1603e+00, 0.0),
    2: (-35.5759, 6.47511e-01, -1.472e+00, 6.43013e+00, -1.35214e+01, 2.57298e+01, 0.0),
    4: (-9.60858, -6.45558e-01, -2.13476e-01, -1.62519e+01, 1.00677e+02, -2.27533e+02, 0.0),
    5: (-15.8493, -2.4501e-01, 2.65305e-01, -5.02538e-01, 1.56351e-01, 2.37133e-01, -1.73812e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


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

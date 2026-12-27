"""US8736986B2/embodiment-2: miniature camera lens, 2 elements, 2.57 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.57 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.056, None),  # 1: stop
    (1.507, 0.647, (1.544, 55.9)),
    (-7.407, 0.673, None),
    (10.972, 0.987, (1.64, 23.3)),
    (2.759, 0.3, None),  # 5
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.80753, -2.2441e-01, 2.5258e+00, -1.855e+01, 5.2727e+01, -4.4931e+01, 6.0882e-09, 0.0),
    3: (0.0, -1.8039e-01, -5.0889e-01, 8.8276e-01, -9.2141e-01, -1.1009e+00, 9.4253e-09, 0.0),
    4: (0.0, -5.1489e-01, -2.6634e-01, 7.4862e+00, -4.3816e+01, 9.6115e+01, -7.8405e+01, -2.5782e+00),
    5: (0.64531, -2.0233e-01, 1.4108e-01, -1.9887e-01, 1.564e-01, -6.2126e-02, 7.8267e-03, 8.7391e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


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

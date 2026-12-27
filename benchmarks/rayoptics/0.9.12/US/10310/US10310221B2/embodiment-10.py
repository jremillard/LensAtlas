"""US10310221B2/embodiment-10: wide-angle lens, 4 elements, 2.25 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.25 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (117.938, 0.392, (1.527, 55.8)),  # 1
    (2.721, 1.624, None),
    (0.0, -0.003, None),  # 3: stop
    (3.391, 1.225, (1.505, 56.5)),
    (-2.445, 0.856, None),  # 5
    (-10.649, 0.48, (1.615, 23.8)),
    (-2.221, 0.22, None),
    (7.068, 1.097, (1.506, 56.8)),
    (2.264, 0.515, None),
    (0.0, 0.3, (1.51, 64.2)),  # 10
    (0.0, 0.394, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (14.719, 1.7756e-01, -9.0967e-02, 3.8695e-02, -9.8844e-03, 1.3315e-03, -8.1206e-05),
    2: (1.6823, 2.1601e-01, -6.9488e-03, -1.1623e-01, 1.4642e-01, -6.5573e-02, 8.49e-03),
    4: (-35.472, 6.0349e-02, -1.8314e-01, 1.9438e-01, -2.7265e-01, 1.9815e-01, -1.3931e-01),
    5: (3.2351, -3.2483e-02, -2.8406e-02, 2.2333e-02, -9.8615e-03, -5.3919e-03, 5.7745e-03),
    6: (63.147, 5.9397e-03, 4.1196e-02, -1.5273e-01, 1.4339e-01, -8.5927e-02, 2.2668e-02),
    7: (-4.3056, 8.1578e-02, -7.3618e-02, 5.4701e-02, -5.2575e-02, 2.4956e-02, -3.8306e-03),
    8: (4.1214, 2.6413e-02, -8.02e-02, 4.2749e-02, -1.0387e-02, 1.2094e-03, -5.439e-05),
    9: (-0.41105, -5.1606e-02, -4.1945e-03, 3.4225e-03, -7.2463e-04, 7.3058e-05, -3.2646e-06),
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

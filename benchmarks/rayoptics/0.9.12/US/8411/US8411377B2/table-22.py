"""US8411377B2/table-22: miniature camera lens, 4 elements, 2.24 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.24 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.30836, 0.421, (1.534, 55.1)),  # 1
    (2.55616, 0.188, None),
    (0.0, 0.177, None),  # 3: stop
    (-13.5038, 0.418, (1.534, 55.1)),
    (-1.67491, 0.2, None),  # 5
    (-0.84806, 0.512, (1.534, 55.1)),
    (-0.5142, 0.07, None),
    (-9.2702, 0.612, (1.614, 25.6)),
    (1.04944, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.51398, 3.78994e-01, -7.81723e-01, 4.65682e+00, -1.49151e+01, 2.43889e+01, -1.64213e+01),
    2: (20.2287, 1.37584e-02, -1.11765e-01, -7.19402e+00, 3.33881e+01, -6.10195e+01, -5.08232e+01),
    4: (-1.0, -5.55188e-01, 7.65457e-01, -1.16918e+01, 2.70203e+01, -4.46606e+00, -3.618e+02),
    5: (-0.027245, -5.08557e-01, -2.04956e-01, 1.68149e+00, 3.59369e-01, -1.49787e+01, 1.86104e+01),
    6: (-1.88476, -8.3283e-01, 3.97238e+00, -1.64256e+01, 5.25719e+01, -7.47312e+01, 3.80886e+01),
    7: (-2.87962, -9.34856e-01, 2.27414e+00, -4.18205e+00, 3.76182e+00, -1.00885e+00, 1.18842e+00),
    8: (-50.0, 8.08533e-02, -5.50046e-01, 2.52386e-01, -1.03876e-01, -2.54336e-02, 4.88813e-03),
    9: (-10.25, -1.17097e-01, 5.74866e-02, -7.65647e-02, 4.94615e-02, -1.54741e-02, 1.74973e-03),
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

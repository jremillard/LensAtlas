"""US9052491B2/embodiment-4: miniature camera lens, 5 elements, 3.68 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.68 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4, None),  # 1: stop
    (1.306, 0.612, (1.544, 55.9)),
    (11.883, 0.035, None),
    (-35.91, 0.23, (1.64, 23.3)),
    (4.694, 0.384, None),  # 5
    (-11.327, 0.328, (1.64, 23.3)),
    (-8.476, 0.447, None),
    (-8.004, 0.401, (1.64, 23.3)),
    (-17.639, 0.072, None),
    (1.927, 0.786, (1.535, 55.7)),  # 10
    (1.43, 0.255, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.531, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.24186, -4.9053e-02, 2.059e-01, -5.8945e-01, 7.5749e-01, -4.0653e-01, 0.0, 0.0),
    3: (-23.581, -1.4428e-01, 9.4878e-02, 5.9792e-01, -1.5585e+00, 1.4021e+00, -4.5626e-01, 0.0),
    4: (-90.0, -1.1657e-01, 1.8968e-01, 6.1591e-01, -1.8818e+00, 1.8913e+00, -6.02e-01, 0.0),
    5: (-5.8244, 6.8048e-03, 4.4766e-01, -1.3999e+00, 3.392e+00, -4.4344e+00, 2.5825e+00, 0.0),
    6: (18.332, -1.5822e-01, 3.2306e-02, -1.6804e+00, 7.553e+00, -1.5872e+01, 1.6131e+01, -6.2299e+00),
    7: (-1.0, -7.4429e-02, -2.6255e-01, -6.7776e-02, 1.4277e+00, -2.7338e+00, 2.2394e+00, -6.4504e-01),
    8: (-1.0, 3.5604e-01, -7.5381e-01, 7.58e-01, -5.742e-01, 2.5108e-01, -5.1088e-02, 3.97e-03),
    9: (-1.0008, 1.9903e-01, -2.6454e-01, 1.4842e-01, -5.4414e-02, 1.4271e-02, -2.3343e-03, 1.6311e-04),
    10: (-2.0153, -3.4464e-01, 2.1562e-01, -7.7302e-02, 1.7566e-02, -2.4797e-03, 1.9874e-04, -6.9048e-06),
    11: (-5.3673, -1.3753e-01, 7.1525e-02, -3.3095e-02, 1.05e-02, -2.0184e-03, 2.089e-04, -8.7935e-06),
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
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

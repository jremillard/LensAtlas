"""US10203486B2/embodiment-2: miniature camera lens, 6 elements, 3.313 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.313 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.89435482, 1.067, (1.544, 55.96)),  # 1
    (3.536846759, 6.183, None),
    (-43.4355569, 7.483, (1.643, 22.47)),
    (-35.6925537, 0.533, None),
    (35.24188597, 9.773, (1.584, 29.89)),  # 5
    (-44.58603118, 0.533, None),
    (0.0, 0.533, None),  # 7: stop
    (6.13146254, 3.304, (1.544, 55.96)),
    (-8.750229908, 0.533, None),
    (-17.88040136, 1.067, (1.643, 22.47)),  # 10
    (4.410244634, 0.572, None),
    (4.521075904, 3.508, (1.544, 55.96)),
    (-17.75726384, 3.181, None),
    (0.0, 1.067, (1.517, 64.13)),
    (0.0, 1.067, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-52.18043, 2.010426e-04, -2.532388e-06, 1.02878e-08, 0.0),
    2: (-0.6827794, 1.386718e-04, 2.948827e-06, 9.591905e-07, 0.0),
    3: (-88.86487, -6.863853e-04, -8.092279e-06, 6.270167e-07, -1.934429e-08),
    4: (39.84248, 1.645713e-03, -9.016161e-05, 2.976894e-06, -4.208639e-08),
    5: (-90.0, 2.597662e-03, -1.224332e-04, 4.017008e-06, -6.302516e-08),
    6: (-90.0, -2.219423e-04, 4.045413e-05, -9.774673e-07, 5.355415e-08),
    8: (-0.2661168, -1.288305e-03, 1.269244e-05, -3.319778e-06, -4.200511e-08),
    9: (-1.767101, -2.061187e-03, 7.217793e-06, 5.387666e-06, -2.896554e-07),
    10: (-71.19537, -5.784411e-03, 2.915645e-04, 3.189034e-06, -3.820214e-07),
    11: (-0.8611702, -5.232599e-03, 2.465737e-04, -1.615638e-06, -2.374182e-07),
    12: (-0.573599, -2.492683e-03, 6.955428e-05, 4.588932e-07, -1.247586e-08),
    13: (10.60903, 5.013174e-04, 9.592629e-05, -5.290801e-06, 3.128857e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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

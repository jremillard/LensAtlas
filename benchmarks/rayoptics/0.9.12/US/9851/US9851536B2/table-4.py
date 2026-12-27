"""US9851536B2/table-4: miniature camera lens, 7 elements, 7.398 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.398 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.540107024, 1.702, (1.565, 58)),  # 1
    (18.14724612, 0.208, None),
    (0.0, 0.165, None),  # 3: stop
    (3.639282865, 0.3, (1.65, 21.4)),
    (2.945398119, 0.519, None),  # 5
    (-32.97337991, 1.172, (1.565, 58)),
    (-6.553207522, 0.244, None),
    (11.83806932, 0.478, (1.607, 26.6)),
    (15.27791187, 1.363, None),
    (-1.539619547, 0.662, (1.65, 21.4)),  # 10
    (-2.001908277, 0.05, None),
    (4.851764306, 1.3, (1.607, 26.6)),
    (-19.48629895, 0.768, None),
    (-7.112479218, 0.581, (1.65, 21.4)),
    (13.14911542, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.044, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.875568, 7.34415e-03, -7.459683e-04, 2.242006e-04, -4.894969e-05, 6.784149e-06, -4.96805e-07, 1.531497e-08),
    2: (-51.0, -3.97345e-03, 1.760892e-03, -1.686811e-04, -6.69724e-05, 2.498565e-05, -3.231451e-06, 1.511465e-07),
    4: (-17.76073, 2.662221e-03, -1.131725e-02, 5.584613e-03, -1.702728e-03, 3.110902e-04, -3.133806e-05, 1.312517e-06),
    5: (-5.680304, -1.308314e-02, 1.646226e-03, -8.461823e-06, -8.784909e-05, 1.92203e-05, -2.039078e-06, 9.781704e-08),
    6: (49.0, 4.964298e-05, 5.872398e-04, -2.155411e-04, 5.116732e-05, -1.669358e-05, 2.690957e-06, -1.356427e-07),
    7: (2.721744, -8.260152e-03, 7.786565e-05, 6.502447e-04, -2.619295e-04, 4.823445e-05, -4.389645e-06, 1.687907e-07),
    8: (-51.0, -1.095602e-02, -3.039081e-03, 1.162066e-03, -3.599534e-04, 5.939494e-05, -4.564835e-06, 1.081353e-07),
    9: (-3.147168, -2.757887e-03, -3.779966e-03, 1.179723e-03, -2.725621e-04, 3.800871e-05, -2.86564e-06, 8.462583e-08),
    10: (-2.41761, 4.473058e-02, -1.811946e-02, 4.871273e-03, -8.658927e-04, 9.27432e-05, -5.422388e-06, 1.338454e-07),
    11: (-1.8098865, 3.215721e-02, -9.953447e-03, 2.395917e-03, -3.804019e-04, 3.621653e-05, -1.817585e-06, 3.786058e-08),
    12: (-2.34969, -1.633779e-02, 2.870284e-03, -4.75189e-04, 4.73424e-05, -3.299378e-06, 1.287761e-07, -2.240515e-09),
    13: (14.23105, -7.157361e-03, 2.43096e-03, -3.351483e-04, 2.166505e-05, -7.320811e-07, 1.263598e-08, -8.27028e-11),
    14: (-1.1420397, -4.765358e-03, 1.500432e-03, -1.853896e-04, 1.332742e-05, -5.53577e-07, 1.204853e-08, -1.054114e-10),
    15: (-5.247552, -4.148944e-03, 4.018766e-04, -3.441282e-05, 1.756637e-06, -5.22693e-08, 8.341542e-10, -5.74774e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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

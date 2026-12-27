"""US8441744B2/embodiment-5: miniature camera lens, 4 elements, 4.27 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.27 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.138, None),  # 1: stop
    (1.5184, 0.449, (1.544, 55.9)),
    (4.2196, 0.09, None),
    (5.8119, 0.332, (1.544, 55.9)),
    (-11.8053, 0.353, None),  # 5
    (-1.27439, 0.628, (1.634, 23.8)),
    (-2.13008, 0.7, None),
    (2.77581, 0.909, (1.535, 56.3)),
    (1.95226, 0.8, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.411, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.828489, -4.17232e-03, -1.1644e-02, 6.1337e-02, -3.20118e-01, 1.92449e-01, 1.38137e-01, -3.34711e-01),
    3: (20.434, -2.81536e-01, -7.35904e-02, 4.21295e-01, -3.45768e-01, -1.98551e-01, -9.4365e-02, 1.98731e-01),
    4: (-1.0, -3.48322e-01, 1.47661e-01, 4.60434e-01, -6.15996e-02, -1.7986e-01, -5.27306e-01, 6.02797e-01),
    5: (-1.0, -2.4878e-01, 1.33934e-01, 4.66328e-01, -6.39847e-01, 4.08078e-01, 1.44378e-02, -2.11255e-01),
    6: (-5.60155, -5.33441e-01, 7.52222e-01, -3.60267e-01, -1.56123e-01, 1.30741e-01, 1.72701e-01, -3.3754e-01),
    7: (-0.232323, -1.07852e-01, 2.56341e-01, -1.12998e-01, 7.62418e-02, -2.08037e-02, -3.71884e-02, 2.25213e-02),
    8: (-22.4342, -1.34865e-01, 5.5626e-02, -1.13877e-02, 2.05673e-04, -1.00536e-04, -9.93958e-05, 5.34325e-05),
    9: (-9.49079, -7.27123e-02, 2.21117e-02, -5.30168e-03, 5.83271e-04, -1.09477e-05, -6.60455e-06, 3.5332e-07),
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

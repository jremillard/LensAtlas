"""US9588320B1/embodiment-3: miniature camera lens, 6 elements, 2.465 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.465 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.03346755, 1.361, (1.497, 81.61)),  # 1
    (7.080166733, 3.452, None),
    (21.57315989, 1.241, (1.565, 58)),
    (3.352706221, 2.381, None),
    (11.50202447, 9.858, (2.003, 19.32)),  # 5
    (9.563819405, 0.161, None),
    (0.0, -0.063, None),  # 7: stop
    (10.29883571, 2.175, (1.565, 58)),
    (-5.532072655, 0.05, None),
    (8.11917442, 2.839, (1.565, 58)),  # 10
    (-14.44016567, 2.451, None),
    (5.371272526, 2.316, (1.65, 21.4)),
    (6.014934648, 0.7, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.227, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.8195718, -1.32598e-05, -2.112071e-06, -6.328691e-08, -5.871e-11),
    4: (-0.5688209, 9.593373e-05, -4.373967e-05, 4.055646e-07, -1.636916e-07),
    8: (-17.64587, -1.779197e-03, -1.872811e-04, -6.426439e-05, 9.550148e-07),
    9: (2.567979, 2.591706e-04, 2.262367e-05, -7.991506e-07, 6.764353e-07),
    10: (-2.47389, -2.143595e-04, 2.139881e-05, -6.463125e-07, -1.103405e-07),
    11: (5.795397, -1.8231e-03, 4.687521e-05, -1.739954e-06, -3.340022e-08),
    12: (-4.261439, -1.445403e-03, -1.829623e-04, -1.048651e-05, -4.245459e-07),
    13: (-2.712638, -1.528489e-03, -1.042897e-04, -3.059272e-06, 1.466901e-07),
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

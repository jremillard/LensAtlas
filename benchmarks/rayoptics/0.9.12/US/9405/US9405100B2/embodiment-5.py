"""US9405100B2/embodiment-5: miniature camera lens, 6 elements, 3.53 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.53 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.125, None),  # 1: stop
    (2.098, 0.412, (1.57, 57.5)),
    (-9.769, 0.04, None),
    (3.157, 0.23, (1.64, 23.3)),
    (1.611, 0.236, None),  # 5
    (7.409, 0.439, (1.544, 55.9)),
    (6.642, 0.167, None),
    (72.487, 0.354, (1.544, 55.9)),
    (-2.019, 0.292, None),
    (-0.951, 0.28, (1.633, 23.4)),  # 10
    (-1.369, 0.199, None),
    (1.577, 0.803, (1.544, 55.9)),
    (1.134, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.029182, -6.1716e-03, -1.9011e-02, 2.5131e-02, -1.0473e-01, 1.711e-01, -1.4692e-01, 0.0),
    3: (-40.0, 3.7462e-03, 9.0896e-02, -2.106e-01, 2.9488e-02, 7.3654e-02, -6.9236e-02, 0.0),
    4: (-39.74, -3.0152e-02, 1.3569e-01, -1.8667e-01, -1.0551e-01, 7.7073e-02, 2.8732e-02, 0.0),
    5: (-8.7375, -2.1965e-02, 2.8108e-02, 7.4668e-02, -3.2137e-01, 2.6333e-01, -4.5979e-02, 0.0),
    6: (-0.24782, -1.0134e-01, -3.5725e-02, 1.142e-01, 1.2721e-02, -1.9191e-02, 0.0, 0.0),
    7: (-10.194, -1.0225e-01, -7.1141e-03, -7.4579e-02, 2.1331e-02, 1.2521e-02, 0.0, 0.0),
    8: (0.0, -1.1202e-01, -1.0862e-02, -2.6754e-03, -8.2421e-02, -1.8457e-02, 1.839e-01, -1.0137e-01),
    9: (0.90561, -3.1565e-02, -2.2451e-02, 3.7699e-02, 5.9365e-02, -4.3189e-03, -7.3347e-03, 0.0),
    10: (-5.5036, -6.6246e-02, -3.0597e-02, 1.5841e-01, -8.0997e-02, -1.0397e-02, 1.264e-02, -2.8705e-03),
    11: (-0.71634, 1.4768e-01, -5.5223e-02, 2.0759e-02, 1.3723e-02, -4.6091e-03, -4.5883e-03, 1.5255e-03),
    12: (-15.362, -1.7629e-01, 9.2042e-02, -5.7974e-02, 3.2714e-02, -1.0165e-02, 1.5483e-03, -9.1738e-05),
    13: (-6.1704, -7.4355e-02, 3.0461e-02, -1.2184e-02, 3.5168e-03, -6.6148e-04, 6.9342e-05, -2.9676e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

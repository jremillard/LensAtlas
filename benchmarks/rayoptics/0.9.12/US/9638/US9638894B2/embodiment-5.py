"""US9638894B2/embodiment-5: miniature camera lens, 5 elements, 4.44 mm, f/2.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.44 / 2.37

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.636, 0.736, (1.544, 55.9)),  # 1
    (7.43, 0.057, None),
    (0.0, 0.064, None),  # 3: stop
    (4.535, 0.25, (1.65, 21.4)),
    (2.515, 0.372, None),  # 5
    (14.889, 0.798, (1.544, 55.9)),
    (-131.347, 0.388, None),
    (61.904, 0.795, (1.65, 21.4)),
    (37.514, 0.091, None),
    (2.859, 0.788, (1.633, 23.4)),  # 10
    (1.851, 0.5, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.318, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.013922, 6.1365e-03, -2.9344e-02, 8.6246e-02, -1.2254e-01, 8.6418e-02, -2.4742e-02, 0.0),
    2: (-90.0, -6.0382e-02, 1.1472e-01, -1.614e-01, 1.9222e-01, -1.6226e-01, 5.8293e-02, 0.0),
    4: (-62.7, -9.2679e-02, 1.2098e-01, -2.3306e-02, -3.5624e-02, -2.8225e-02, 4.6216e-02, 0.0),
    5: (-25.491, 8.9094e-02, -1.3154e-01, 3.8442e-01, -4.7473e-01, 2.7227e-01, -4.0433e-02, 0.0),
    6: (-1.0, -5.2575e-02, -2.1127e-02, 1.1428e-01, -2.5091e-01, 2.4059e-01, -9.6054e-02, 0.0),
    7: (-90.0, -4.371e-02, -1.9523e-02, -7.6674e-03, 2.6962e-02, -3.2873e-02, 1.7442e-02, -3.6771e-03),
    8: (-68.947, 2.988e-02, -9.1345e-02, 8.0991e-02, -7.7617e-02, 4.6136e-02, -1.8109e-02, 3.1021e-03),
    9: (-18.066, -7.3865e-02, 6.1746e-02, -3.2674e-02, 8.4208e-03, -1.0178e-03, 4.6948e-05, 0.0),
    10: (-1.762, -2.4024e-01, 9.6558e-02, -1.8147e-02, 1.4367e-03, 3.3382e-05, -1.2798e-05, 5.8295e-07),
    11: (-1.0532, -1.6791e-01, 6.5983e-02, -2.0324e-02, 4.1506e-03, -5.1217e-04, 3.4427e-05, -9.6793e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

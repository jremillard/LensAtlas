"""US12461342B2/table-5: miniature camera lens, 7 elements, 1.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.123, 0.8, (1.776, 49.6)),  # 1
    (3.91, 1.746, None),
    (388.114, 0.8, (1.623, 60.3)),
    (3.9, 1.639, None),
    (-4.805, 1.651, (1.613, 26.9)),  # 5
    (-3.3, 0.743, None),
    (-4.88, 1.439, (1.53, 46.3)),
    (-2.861, 0.11, None),
    (0.0, 0.272, None),  # 9: stop
    (3.638, 2.001, (1.503, 56.4)),  # 10
    (-3.4, 0.196, None),
    (-3.393, 0.8, (1.674, 19.7)),
    (4.894, 0.272, None),
    (4.13, 2.432, (1.623, 60.3)),
    (-9.75, 0.6, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.5, 67)),
    (0.0, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.5092e-02, -1.2069e-03, 1.1994e-05, 9.7747e-07),
    4: (0.0, 2.3267e-02, 9.9777e-04, -1.1596e-04, -8.0312e-05),
    5: (0.0, -2.7332e-03, 1.0155e-03, -1.1108e-04, 0.0),
    6: (0.0, 1.383e-02, 1.611e-05, 1.3238e-04, 1.1462e-05),
    7: (0.0, 1.0028e-02, -3.9738e-03, 5.9993e-04, -1.9428e-04),
    8: (0.0, -2.4315e-03, 1.3333e-03, -5.1714e-04, 4.2761e-05),
    10: (0.0, -4.7141e-03, 2.7249e-03, -7.6289e-04, 9.7502e-05),
    11: (0.0, -2.0003e-02, 1.7069e-02, -5.3855e-03, 6.4342e-04),
    12: (0.0, -1.626e-02, 1.615e-02, -5.736e-03, 7.1246e-04),
    13: (0.0, -4.4228e-03, 3.5464e-03, -6.0947e-04, 4.3616e-05),
    14: (-1.9132, -9.853e-03, 2.5914e-03, -3.2254e-04, 1.334e-05),
    15: (-5.2419, -1.0965e-03, 1.061e-03, -1.9557e-04, 6.6678e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

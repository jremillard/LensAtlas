"""US10197772B2/embodiment-5: camera lens, 5 elements, 4.05 mm, f/1.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.05 / 1.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.338, 1.9, (1.805, 25.5)),  # 1
    (3.066, 3.057, None),
    (-3.795, 1.287, (1.639, 23.5)),
    (-3.846, 0.08, None),
    (-19.608, 3.9, (1.697, 48.5)),  # 5
    (-5.156, 0.651, None),
    (0.0, 2.7, None),  # 7: stop
    (8.38, 3.144, (1.534, 55.9)),
    (-1.002, 0.076, None),
    (-1.022, 1.311, (1.639, 23.5)),  # 10
    (-5.5, 2.0, None),
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.727, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.26049, 8.203e-04, 7.1801e-04, 0.0, 0.0),
    4: (-3.3353, -4.0015e-03, 5.8067e-04, 0.0, 0.0),
    8: (4.3142, 2.2487e-04, 2.3093e-04, -9.0602e-05, 4.6184e-06),
    9: (-6.1537, -2.1233e-03, -1.2998e-03, 2.3414e-04, -9.0121e-06),
    10: (-6.1623, -4.509e-03, -6.932e-04, 2.798e-04, -1.3967e-05),
    11: (-42.934, -3.0627e-03, 8.8081e-04, 7.7878e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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

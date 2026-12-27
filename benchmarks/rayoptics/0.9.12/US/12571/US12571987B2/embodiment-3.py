"""US12571987B2/embodiment-3: camera lens, 4 elements, 18.001 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 18.001 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.229, 1.001, (1.498, 81.6)),  # 1: stop
    (-46.247, 0.148, None),
    (25.712, 0.4, (1.537, 55.7)),
    (15.826, 0.3, None),
    (15.8359, 0.4, (1.537, 55.7)),  # 5
    (11.0379, 0.145, None),
    (4.50157, 0.8, (1.644, 23.5)),
    (3.202, 1.0, None),
    (0.0, 2.5, (1.518, 64.2)),
    (0.0, 11.5, (1.518, 64.2)),  # 10
    (0.0, 3.0, (1.518, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.21, (1.518, 64.2)),
    (0.0, 0.297, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (23.54978475, -7.95947e-04, 2.60425e-05),
    4: (24.73861693, -1.35536e-04, -3.97628e-05),
    5: (-33.69839484, 1.1868e-03, 1.17472e-04),
    6: (-6.633497026, 1.22465e-04, 2.03323e-04),
    7: (1.386368601, -1.414292e-03, -4.50214e-04),
    8: (0.374421533, -1.05035e-03, -6.80993e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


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
out["bf"] = first_order(lens).bfl
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

"""US8462449B2/embodiment-1: miniature camera lens, 3 elements, 4.37 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.37 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.134, None),  # 1: stop
    (1.80792, 0.657, (1.544, 55.9)),
    (53.9695, 0.746, None),
    (-0.55364, 0.285, (1.634, 23.8)),
    (-0.87864, 0.073, None),  # 5
    (2.69835, 2.31, (1.535, 56.3)),
    (-18.0719, 0.6, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 0.712, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-9.25079, 1.61459e-01, -1.8501e-01, 1.17771e-01, -1.28998e-01, 1.87062e-02),
    3: (0.0, -7.80223e-02, -2.04375e-01, 2.11598e-01, -1.64901e-01, 0.0),
    4: (-1.21057, 8.57517e-02, -6.22454e-02, 3.89978e-01, -9.94783e-02, -1.95944e-01),
    5: (-1.36572, -4.87802e-02, 3.15433e-01, -7.47962e-02, 4.00796e-02, -3.80479e-02),
    6: (-40.9976, -1.1862e-02, 5.08726e-03, -1.49233e-03, 2.9341e-04, -2.44457e-05),
    7: (-1.0, -1.56659e-02, 5.45353e-04, 1.19807e-04, -3.9906e-05, 2.45702e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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

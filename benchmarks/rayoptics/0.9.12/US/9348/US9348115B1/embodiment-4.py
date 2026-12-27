"""US9348115B1/embodiment-4: miniature camera lens, 5 elements, 1.2 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.2 / 2.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.169, 0.8, (1.724, 38.1)),  # 1
    (2.414, 2.449, None),
    (-4.754, 3.292, (1.639, 23.5)),
    (-2.356, 0.833, None),
    (0.0, 0.056, None),  # 5: stop
    (5.866, 0.96, (1.544, 55.9)),
    (-1.242, 0.112, None),
    (-0.618, 0.3, (1.639, 23.5)),
    (-2.407, 0.05, None),
    (1.3, 0.685, (1.544, 55.9)),  # 10
    (-8.297, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.4, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.704, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.39453, 3.8865e-03, -2e-03, 3.0913e-04, -1.5003e-05),
    4: (-6.3682, -1.5376e-02, 4.2303e-03, -6.9971e-04, 5.4637e-05),
    6: (-99.0, 1.4428e-01, -4.5306e-01, 9.9742e-01, -1.3072e+00),
    7: (-1.8708, -3.0455e-01, 3.1152e-01, -3.058e-01, 4.5835e-02),
    8: (-3.5947, -4.0794e-01, 8.3902e-01, -8.7187e-01, 4.2659e-01),
    9: (-99.0, 2.0053e-03, 9.2919e-02, -3.5895e-02, 2.3411e-02),
    10: (-4.8487, -5.1443e-03, 4.3992e-02, -3.999e-02, 7.6013e-03),
    11: (26.476, 1.7479e-01, -7.2649e-02, 2.6162e-03, 1.0901e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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

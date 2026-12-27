"""US9176305B2/example-8: camera lens, 6 elements, 4.14 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.14 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.4886, 1.75, (1.58913, 61.1)),  # 1
    (3.3535, 1.75, None),
    (15.9048, 2.5, (1.7725, 49.6)),
    (-16.7861, 0.25, None),
    (0.0, 0.7, None),  # 5: stop
    (-13.1461, 0.8, (1.58362, 30.2)),
    (6.33, 0.5, None),
    (19.9125, 2.95, (1.58913, 61.1)),
    (-3.9576, 0.15, None),
    (4.9183, 2.85, (1.5338, 56)),  # 10
    (-6.4421, 1.0, None),
    (-4.4626, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.1295, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 2.8705887e-02, -8.2653803e-02, 9.2590165e-02, -5.9247453e-02, 1.9778276e-02, -2.9205973e-03),
    7: (-1.0, 7.5907e-03, -1.4064467e-02, 6.2793869e-03, 2.2349364e-03, -2.2440534e-03, 4.2507606e-04),
    10: (-1.0, 4.3767109e-04, 5.2163893e-04, -3.7193457e-04, 6.4924571e-04, -2.0900936e-04, 2.8735876e-05),
    11: (-1.0, 4.2535131e-03, -5.7388776e-03, 4.4347984e-03, -1.7204544e-03, 3.7825889e-04, -3.189463e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

"""US10203486B2/embodiment-5: miniature camera lens, 6 elements, 3.326 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.326 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.27333908, 5.049, (1.544, 55.96)),  # 1
    (4.620825358, 7.728, None),
    (-6.444926741, 5.836, (1.544, 55.96)),
    (-8.700162652, 0.589, None),
    (18.56520374, 3.538, (1.63, 24.67)),  # 5
    (-1514.541561, 3.393, None),
    (0.0, 0.5, None),  # 7: stop
    (7.96464892, 4.768, (1.535, 56.13)),
    (-5.667470544, 0.582, None),
    (-5.196659282, 1.0, (1.643, 22.47)),  # 10
    (-49.6050384, 1.632, None),
    (6.282648769, 3.329, (1.535, 56.13)),
    (47.92012226, 0.986, None),
    (0.0, 1.0, (1.517, 64.13)),
    (0.0, 0.996, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6
    1: (-4.485345, 1.446209e-05, -4.467507e-08),
    2: (-0.1614099, 2.993064e-05, -6.940177e-07),
    3: (0.0, 4.353085e-04, 2.584091e-06),
    4: (0.0, -5.846935e-05, 0.0),
    5: (0.0, -1.853708e-04, 0.0),
    6: (-38.65135, 1.937483e-04, 0.0),
    8: (-0.4477662, 2.219277e-04, 0.0),
    9: (0.0, 5.432574e-04, 0.0),
    10: (0.0, 5.527727e-04, 0.0),
    11: (0.0, 3.759877e-04, 0.0),
    12: (0.0, -1.846794e-04, 0.0),
    13: (0.0, 3.373961e-04, 0.0),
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

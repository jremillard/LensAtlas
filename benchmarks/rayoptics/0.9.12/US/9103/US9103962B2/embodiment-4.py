"""US9103962B2/embodiment-4: wide-angle lens, 6 elements, 3.19 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.19 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.604, 0.8, (1.487, 70.4)),  # 1
    (3.437, 2.906, None),
    (-1.372, 0.53, (1.535, 56.3)),
    (-2.098, 0.2, None),
    (2.467, 1.048, (1.535, 56.3)),  # 5
    (-84.446, 0.897, None),
    (0.0, 0.1, None),  # 7: stop
    (11.55, 2.623, (1.62, 60.3)),
    (-3.175, 0.479, None),
    (-0.759, 0.464, (1.634, 23.8)),  # 10
    (-1.624, 0.1, None),
    (2.476, 1.742, (1.535, 56.3)),
    (-6.757, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.1, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-3.9798, -1.7353e-02, -1.37e-03, 2.5775e-03, -6.3828e-04, 6.9855e-05, -3.4519e-06, 5.9178e-08),
    4: (-9.0884, -5.3942e-02, 1.9618e-02, -4.8198e-03, 1.0497e-03, -1.6239e-04, 1.3661e-05, -4.4464e-07),
    5: (-4.3425, -8.5344e-03, -1.5075e-02, 1.8183e-02, -9.3997e-03, 2.9308e-03, -5.1766e-04, 3.8897e-05),
    6: (17.081, -7.9297e-03, -1.0683e-02, 1.1762e-02, -5.7196e-03, 1.8102e-03, -3.7071e-04, 3.56e-05),
    10: (-2.5779, -3.1703e-03, 3.3446e-02, -4.0078e-02, 3.068e-02, -1.3607e-02, 3.0815e-03, -2.7847e-04),
    11: (-7.277, 5.3747e-03, 2.6046e-02, -1.9346e-02, 9.2876e-03, -2.4705e-03, 3.1136e-04, -1.3615e-05),
    12: (-10.359, -2.3354e-02, 1.4899e-02, -6.1319e-03, 1.7108e-03, -2.8343e-04, 2.5469e-05, -9.7059e-07),
    13: (-1.903, -1.4206e-03, 3.7708e-03, -2.0774e-03, 6.4042e-04, -1.178e-04, 1.2457e-05, -5.6402e-07),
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

"""US8736977B2/embodiment-6: miniature camera lens, 5 elements, 4.26 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.26 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.163, None),  # 1: stop
    (1.82055, 0.655, (1.544, 55.9)),
    (-7.0871, 0.1, None),
    (-4.5045, 0.24, (1.64, 23.3)),
    (-27.4725, 0.57, None),  # 5
    (-1.31589, 0.284, (1.64, 23.3)),
    (-1.76477, 0.386, None),
    (-1.80882, 0.432, (1.544, 55.9)),
    (-1.90997, 0.1, None),
    (1.68582, 0.9, (1.535, 56.3)),  # 10
    (1.55038, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.604, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.376, 2.43026e-02, -3.87314e-02, 5.78846e-02, -6.95431e-02, 0.0, 0.0, 0.0),
    3: (-63.8649, -3.75462e-02, -1.23816e-02, -3.28451e-02, -1.38919e-02, 0.0, 0.0, 0.0),
    4: (-11.3631, -1.89375e-03, -3.56125e-03, -3.80298e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, -2.92908e-02, -1.00093e-02, -4.55065e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.362892, -9.55072e-02, 8.77833e-02, 7.81118e-03, 6.20598e-02, 0.0, 0.0, 0.0),
    7: (-0.241713, -2.41286e-02, 3.53507e-02, 5.36983e-03, 2.33132e-02, 0.0, 0.0, 0.0),
    8: (1.0, 3.18965e-01, -2.74601e-01, 1.52402e-01, -4.42844e-02, 3.98919e-03, 0.0, 0.0),
    9: (-0.878455, 5.30996e-02, -1.00825e-02, 2.15731e-03, -9.11952e-03, 8.02151e-03, -3.19085e-03, 4.45466e-04),
    10: (-4.33799, -1.32124e-01, 6.1574e-02, -1.40644e-02, 1.75045e-03, -1.05899e-04, 1.80333e-06, 0.0),
    11: (-3.97602, -7.37207e-02, 2.22614e-02, -4.70023e-03, 6.29293e-04, -4.22908e-05, 7.92731e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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

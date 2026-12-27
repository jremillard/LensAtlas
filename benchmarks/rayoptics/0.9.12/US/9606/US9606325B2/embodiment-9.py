"""US9606325B2/embodiment-9: miniature camera lens, 5 elements, 6.05 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.05 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.714, 0.833, (1.535, 55.7)),  # 1
    (-6.484, 0.075, None),
    (0.0, 0.035, None),  # 3: stop
    (15.406, 0.38, (1.65, 21.4)),
    (2.539, 0.259, None),  # 5
    (-5.437, 0.25, (1.65, 21.4)),
    (11.689, 1.195, None),
    (-5.089, 0.911, (1.535, 55.7)),
    (-1.69, 0.575, None),
    (11.289, 0.444, (1.535, 55.7)),  # 10
    (2.11, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.492, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.27605, 9.5262e-03, 7.5548e-03, -1.1387e-02, 1.0479e-02, -1.4643e-03, 0.0),
    2: (13.135, 8.6937e-02, -1.4717e-01, 2.2263e-01, -1.462e-01, 3.5454e-02, -5.9999e-05),
    4: (-18.636, 4.3631e-02, -1.5078e-01, 3.1981e-01, -2.3587e-01, 4.9284e-02, 0.0),
    5: (-3.324, 3.6441e-03, 5.8889e-02, -1.3967e-01, 5.6494e-01, -3.523e-01, 0.0),
    6: (26.897, 8.4031e-02, -1.7106e-02, 4.3798e-03, 3.2081e-01, -2.2061e-01, 0.0),
    7: (25.832, 9.8015e-02, 1.4764e-02, -1.9119e-02, 1.1567e-01, -1.0607e-01, 0.0),
    8: (11.06, -8.4686e-03, -3.6163e-02, 1.9175e-02, -4.1671e-03, 1.5186e-03, 0.0),
    9: (-0.23676, 8.7891e-03, -3.7728e-02, 2.5847e-02, -9.8083e-03, 1.4459e-03, 0.0),
    10: (7.8666, -1.5289e-01, 2.6113e-02, 1.6929e-02, -8.4995e-03, 1.1118e-03, 0.0),
    11: (-0.61097, -1.9384e-01, 7.815e-02, -2.4219e-02, 5.4231e-03, -8.188e-04, 5.8683e-05),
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

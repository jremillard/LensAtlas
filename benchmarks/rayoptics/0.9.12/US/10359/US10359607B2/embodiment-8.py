"""US10359607B2/embodiment-8: camera lens, 5 elements, 4.58 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.58 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.237, 0.6, (1.804, 46.5)),  # 1
    (3.0, 1.268, None),
    (4.609, 2.256, (1.806, 40.9)),
    (-19.054, 0.076, None),
    (0.0, 0.292, None),  # 5: stop
    (14.561, 0.43, (1.66, 20.4)),
    (2.659, 0.087, None),
    (3.662, 1.956, (1.544, 56)),
    (-2.286, 1.4, None),
    (5.246, 0.643, (1.544, 56)),  # 10
    (1.623, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.462, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (45.741, -8.5953e-02, 1.5251e-01, -3.3294e-01, 4.2778e-01, -3.0832e-01, 9.5268e-02, 0.0),
    7: (-5.6043, -1.0238e-01, 1.7927e-01, -2.1364e-01, 1.5226e-01, -6.1433e-02, 1.0536e-02, 0.0),
    8: (-37.269, 9.5201e-03, 3.1717e-02, -2.9169e-02, 1.4321e-02, -4.0588e-03, 5.6725e-04, -2.8248e-05),
    9: (-1.4935, -1.497e-02, 1.4631e-02, -1.8036e-02, 1.5214e-02, -6.9992e-03, 1.7339e-03, -1.712e-04),
    10: (-89.38, -7.6399e-02, 6.8066e-03, 1.217e-03, 6.9073e-05, -2.3745e-04, 5.3795e-05, -3.5458e-06),
    11: (-5.7809, -3.5193e-02, 6.4399e-03, -7.3951e-04, 3.5207e-05, 3.588e-07, -1.1873e-07, 5.5059e-09),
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

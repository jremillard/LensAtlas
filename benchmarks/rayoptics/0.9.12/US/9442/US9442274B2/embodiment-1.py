"""US9442274B2/embodiment-1: miniature camera lens, 6 elements, 4.01 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.01 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.244, None),  # 1: stop
    (2.025, 0.616, (1.544, 55.9)),
    (157.158, 0.118, None),
    (3.176, 0.292, (1.65, 21.4)),
    (1.859, 0.576, None),  # 5
    (43.655, 0.278, (1.535, 55.7)),
    (-3.873, 0.196, None),
    (-1.153, 0.482, (1.544, 55.9)),
    (-1.377, 0.05, None),
    (-5.709, 0.349, (1.64, 23.3)),  # 10
    (-20.948, 0.05, None),
    (1.401, 0.8, (1.544, 55.9)),
    (1.38, 0.5, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.839, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.94815, -2.2951e-02, 2.2564e-02, -8.0335e-02, 7.9651e-02, -3.8137e-02, -9.56e-04, 0.0),
    3: (-1.0, -6.0032e-02, 3.2957e-02, 4.8636e-02, -1.5823e-01, 1.1429e-01, -3.0549e-02, 0.0),
    4: (-1.0, -1.5085e-01, 1.0162e-01, 5.1027e-02, -2.2253e-01, 1.6797e-01, -3.7803e-02, 0.0),
    5: (-4.1393, -4.6188e-02, 4.4825e-02, 6.7158e-02, -1.9538e-01, 1.5336e-01, -4.4335e-02, 0.0),
    6: (-1.0, -7.0437e-02, -1.293e-01, 3.3448e-01, -6.2648e-01, 4.7669e-01, -1.2847e-01, 1.9329e-03),
    7: (1.0, 3.5278e-02, -1.1281e-01, 2.0997e-01, -3.183e-01, 2.1785e-01, -5.8816e-02, 5.615e-03),
    8: (-5.1888, -4.8174e-02, 1.1664e-01, -4.0743e-02, 5.4138e-03, -1.3382e-03, 3.4642e-04, 0.0),
    9: (-1.3152, -2.5599e-02, 1.142e-01, -1.5067e-01, 1.3205e-01, -5.7848e-02, 1.1908e-02, -9.2453e-04),
    10: (-9.7469, 2.5593e-02, -2.333e-02, 7.8411e-03, -1.3612e-03, 1.4495e-04, -6.5429e-05, 0.0),
    11: (1.8346, -8.2265e-03, -1.3635e-02, 9.4654e-03, -2.8654e-03, 5.6722e-04, -9.0844e-05, 7.1724e-06),
    12: (-5.6673, -5.5558e-02, -1.5016e-02, 1.189e-02, -2.5316e-03, 2.408e-04, -9.0214e-06, 3.0208e-08),
    13: (-3.7975, -5.6705e-02, 8.2426e-03, -6.3618e-04, -9.8906e-05, 2.8684e-05, -3.0826e-06, 1.5358e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

"""US12717117B2/embodiment-3: miniature camera lens, 6 elements, 3.61 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.61 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.3333, 0.2, (1.545, 56.1)),  # 1
    (1.8795, 0.694, None),
    (0.0, 0.04, None),  # 3: stop
    (-9.0909, 0.636, (1.544, 56)),
    (-1.8342, 0.1, None),  # 5
    (0.0, 4.2, (1.933, 18.8)),
    (0.0, 0.5, None),
    (7.6336, 0.23, (1.686, 18.4)),
    (2.6073, 0.062, None),
    (3.5414, 1.82, (1.544, 56)),  # 10
    (-4.1417, 0.1, None),
    (0.0, 0.992, None),
    (-7.4074, 1.172, (1.544, 56)),
    (-1.8076, 0.208, None),
    (1.6351, 0.477, (1.686, 18.4)),  # 15
    (0.9654, 0.957, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.321, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (19.4662, 9.9010126e-02, -1.8264831e-01, 1.5815657e-01, -1.335755e-01, 8.2886832e-02, -3.0324354e-02, 4.7758492e-03, 0.0, 0.0, 0.0, 0.0),
    2: (-2.31687, 2.0802549e-01, -1.3218043e-01, -5.2990846e-02, 3.7965958e-01, -6.1248411e-01, 4.6530871e-01, -1.3320007e-01, 0.0, 0.0, 0.0, 0.0),
    4: (-88.8129, 7.5042457e-03, 2.3109616e-03, 1.9238736e-02, -5.2915641e-02, 6.6517981e-02, -3.9124476e-02, 9.8277122e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-0.329186, -8.0382018e-03, -6.2260301e-03, 4.8885025e-03, -2.9467701e-02, 4.6829322e-02, -3.6495265e-02, 1.1316079e-02, 0.0, 0.0, 0.0, 0.0),
    8: (-80.2658, -4.6586578e-02, 8.3946692e-02, -7.6690073e-02, 3.8432239e-02, -8.1285827e-03, -2.0479434e-03, 2.0190599e-03, -6.6450249e-04, 1.1876546e-04, -1.1472089e-05, 4.7027283e-07),
    9: (-7.639, -4.2988207e-02, 7.9109498e-02, -7.3714993e-02, 4.3131792e-02, -1.6825955e-02, 4.4661944e-03, -8.0363646e-04, 9.4523732e-05, -6.5936747e-06, 2.0713784e-07, 0.0),
    10: (-10.2839, 2.0835139e-02, -2.5266381e-02, 2.0685937e-02, -1.1347836e-02, 4.3933658e-03, -1.1976357e-03, 2.2151549e-04, -2.6147871e-05, 1.7642709e-06, -5.1568763e-08, 0.0),
    11: (0.409481, 3.5841017e-02, -1.839317e-02, 2.8628757e-04, 3.4430311e-03, -1.660455e-03, 3.951276e-04, -5.2974582e-05, 3.7979191e-06, -1.1184964e-07, 0.0, 0.0),
    13: (-84.8353, 6.4731713e-02, -1.9067262e-02, -8.8259187e-04, 2.049422e-03, -6.1067698e-04, 9.0921009e-05, -7.3130405e-06, 2.9327355e-07, -4.3398119e-09, 0.0, 0.0),
    14: (-6.97843, 6.9699567e-03, 3.3713967e-02, -3.2402847e-02, 1.4792643e-02, -4.1846287e-03, 7.870495e-04, -9.9387095e-05, 8.1359568e-06, -3.8936029e-07, 8.2125058e-09, 0.0),
    15: (-1.7454, -5.296428e-02, -9.6892009e-03, 5.3732754e-03, -1.0635739e-03, 1.3882579e-04, -2.1023956e-05, 3.5784678e-06, -3.9120314e-07, 2.1758031e-08, -4.7602436e-10, 0.0),
    16: (-2.04259, -8.1309228e-02, 1.9317342e-02, -3.09059e-03, 4.3886179e-04, -6.712305e-05, 7.3398081e-06, -4.2003635e-07, 9.4935076e-09, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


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

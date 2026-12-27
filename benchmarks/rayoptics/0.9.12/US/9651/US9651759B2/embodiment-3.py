"""US9651759B2/embodiment-3: miniature camera lens, 6 elements, 3.27 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.27 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.013, None),  # 1: stop
    (5.367, 0.241, (1.535, 55.7)),
    (9.289, 0.2, None),
    (2.487, 0.613, (1.544, 55.9)),
    (-4.305, 0.1, None),  # 5
    (-65.974, 0.238, (1.64, 23.3)),
    (3.208, 0.466, None),
    (-6.246, 0.591, (1.544, 55.9)),
    (-2.138, 0.178, None),
    (-0.886, 0.221, (1.661, 20.4)),  # 10
    (-1.226, 0.1, None),
    (0.929, 0.688, (1.544, 55.9)),
    (0.82, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.238, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-39.156, -1.0152e-01, -6.9371e-02, 3.587e-02, -5.716e-02, -1.1958e-02, 8.0427e-02, 0.0),
    3: (-44.004, -2.0754e-01, -2.6092e-02, 2.8442e-02, 1.8083e-02, 0.0, 0.0, 0.0),
    4: (-2.8493, -5.0942e-02, -9.1988e-02, 1.1542e-01, -5.6307e-02, 0.0, 0.0, 0.0),
    5: (-17.073, -9.2947e-02, 1.0299e-01, -1.0503e-01, -2.7587e-02, 6.5846e-02, -2.6338e-02, 0.0),
    6: (-90.0, -1.3536e-01, 1.886e-01, 2.3396e-03, -1.3493e-01, 5.7198e-02, -9.649e-04, 0.0),
    7: (-20.944, -8.7279e-03, -1.3804e-02, 1.5192e-01, -1.8854e-01, 1.0376e-01, -2.6212e-02, 0.0),
    8: (-55.426, -8.0353e-02, -7.5364e-03, -3.5041e-02, -8.7072e-03, 1.0988e-02, 6.8306e-02, -3.9537e-02),
    9: (1.2271, -9.6037e-02, -1.184e-02, 2.3956e-02, 3.0972e-02, -6.6598e-03, -2.3278e-03, 0.0),
    10: (-6.6406, -1.8626e-01, -3.1936e-02, 1.4529e-01, -4.467e-02, -1.1205e-02, 2.8965e-03, 6.0559e-04),
    11: (-0.54174, 9.7935e-02, -3.0281e-02, 5.441e-03, 8.2564e-03, -1.5274e-03, -2.047e-03, 7.9607e-04),
    12: (-7.0183, -1.1594e-01, 4.9439e-02, -3.9503e-02, 2.1355e-02, -5.9538e-03, 8.397e-04, -4.8857e-05),
    13: (-3.5762, -6.7942e-02, 2.6339e-02, -9.2505e-03, 2.2432e-03, -3.5437e-04, 3.2368e-05, -1.2926e-06),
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

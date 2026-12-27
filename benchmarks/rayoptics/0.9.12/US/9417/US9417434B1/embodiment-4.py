"""US9417434B1/embodiment-4: miniature camera lens, 6 elements, 3.52 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.52 / 2.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.32, 0.369, (1.544, 55.9)),  # 1
    (-3.365, 0.03, None),
    (0.0, 0.194, None),  # 3: stop
    (3.528, 0.53, (1.64, 23.3)),
    (1.47, 0.113, None),  # 5
    (3.432, 0.596, (1.544, 55.9)),
    (-2.588, 0.534, None),
    (-2.929, 0.4, (1.64, 23.3)),
    (-3.249, 0.195, None),
    (2.371, 0.57, (1.544, 55.9)),  # 10
    (0.995, 0.236, None),
    (-43.29, 0.3, (1.544, 55.9)),
    (-5.286, 0.2, None),
    (0.0, 0.248, (1.517, 64.2)),
    (0.0, 0.133, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.49603, -6.662e-02, -1.6188e-02, 2.9899e-02, -1.0378e-01, 1.0062e-01, -6.3444e-02),
    2: (-1.0, -9.0589e-02, 1.4886e-01, -1.5991e-01, -1.2666e-01, 3.3688e-01, -2.0644e-01),
    4: (13.183, -2.3468e-01, 2.7849e-01, -4.1209e-01, 4.9345e-02, 3.4274e-01, -3.9035e-01),
    5: (-6.2821, -1.1473e-01, 1.4583e-01, -1.7985e-01, 1.1253e-01, -2.8277e-02, -9.8233e-03),
    6: (-1.0, -1.0515e-01, 8.5972e-02, 1.3136e-02, 2.3625e-02, -4.6174e-02, 2.11e-02),
    7: (-1.8676, -4.4129e-02, -9.8688e-02, 9.394e-02, -4.8994e-05, -6.8198e-02, 5.2555e-02),
    8: (-6.5326, 1.0589e-01, -4.8937e-01, 4.6954e-01, -3.6505e-01, 1.2217e-01, -1.8399e-02),
    9: (1.9599, 8.3105e-02, -2.0227e-01, 1.6358e-01, -6.8366e-02, -1.0448e-02, 2.0657e-02),
    10: (1.8472, -5.622e-01, 2.854e-01, -8.0097e-02, -7.7121e-03, -5.3454e-02, 3.4221e-02),
    11: (-4.8893, -2.3016e-01, 1.1134e-01, -3.2747e-02, -2.5509e-02, 1.6508e-02, -2.4015e-03),
    12: (-50.0, -2.7902e-02, 5.0618e-03, -1.3654e-02, 1.9422e-03, 1.2098e-03, -2.2286e-04),
    13: (-90.0, 1.365e-02, 2.8433e-03, -1.1332e-03, -1.2545e-04, -3.5246e-04, 7.5869e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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

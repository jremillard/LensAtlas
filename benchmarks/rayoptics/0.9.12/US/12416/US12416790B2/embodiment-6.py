"""US12416790B2/embodiment-6: wide-angle lens, 5 elements, 2.83 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.83 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.093, None),  # 1: stop
    (1.2629, 0.379, (1.545, 56.1)),
    (3.1239, 0.117, None),
    (3.8062, 0.19, (1.669, 19.5)),
    (2.5364, 0.092, None),  # 5
    (0.0, 0.063, None),
    (53.1148, 0.265, (1.544, 56)),
    (-4.2138, 0.567, None),
    (3.6985, 0.361, (1.669, 19.5)),
    (1.6822, 0.102, None),  # 10
    (0.6472, 0.386, (1.534, 55.9)),
    (0.6421, 0.396, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.33, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.894327, 3.73266959e-02, -8.42313497e-02, 5.29985166e-01, -2.31765944e+00, 2.47656276e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-11.2591, -2.00316189e-01, -2.31408145e-01, 3.52217004e-01, -2.15412504e+00, 1.45776694e+00, 1.00446676e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (12.8495, -5.5458621e-01, 7.80450777e-01, -6.27358387e+00, 3.11403266e+01, -9.01664873e+01, 1.61442232e+02, -1.15192637e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-8.56732, -2.7235392e-01, 2.88683543e-01, -1.15364511e-01, 1.69651783e+00, -3.87473117e+00, 4.0986447e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-19.7118, -1.82380148e-01, -6.18754721e-01, 6.57525973e+00, -2.77831728e+01, 6.7235017e+01, -8.24705728e+01, 3.74917418e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-15.4627, -9.79893925e-02, -1.65618006e+00, 1.13306884e+01, -4.09401131e+01, 9.02082542e+01, -1.14004576e+02, 7.60158551e+01, -2.09019698e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-44.7793, 3.70433324e-01, -1.73851531e+00, 5.3640349e+00, -1.33137122e+01, 2.21556196e+01, -2.36857073e+01, 1.5830777e+01, -6.33936381e+00, 1.38542928e+00, -1.26814805e-01, 0.0, 0.0, 0.0),
    10: (-43.9129, -1.27779074e-01, 1.25517844e+00, -4.34078074e+00, 7.57494019e+00, -8.30623189e+00, 6.13475252e+00, -3.10274647e+00, 1.05679149e+00, -2.30500767e-01, 2.89166634e-02, -1.57949104e-03, 0.0, 0.0),
    11: (-4.90355, -1.00326439e+00, 2.35473446e+00, -4.58687667e+00, 5.86404931e+00, -4.82031013e+00, 2.64074686e+00, -9.90390196e-01, 2.56357362e-01, -4.51761691e-02, 5.18643925e-03, -3.5026829e-04, 1.05655835e-05, 0.0),
    12: (-3.40768, -6.8000932e-01, 1.36631711e+00, -2.24921349e+00, 2.62541371e+00, -2.1173452e+00, 1.1966468e+00, -4.80365483e-01, 1.37499316e-01, -2.78341234e-02, 3.88828241e-03, -3.56174747e-04, 1.92321689e-05, -4.63504177e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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

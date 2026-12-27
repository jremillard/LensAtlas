"""US9442268B2/embodiment-4: miniature camera lens, 4 elements, 2.64 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.64 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.145, None),  # 1: stop
    (1.108, 0.505, (1.544, 55.9)),
    (-6.351, 0.03, None),
    (-16.29, 0.23, (1.634, 23.8)),
    (2.334, 0.462, None),  # 5
    (-1.162, 0.429, (1.544, 55.9)),
    (-0.772, 0.039, None),
    (1.225, 0.359, (1.544, 55.9)),
    (0.657, 0.42, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.433, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1224, 2.1855e-02, 5.4404e-01, -3.4162e+00, 8.4391e+00, -8.1402e+00, -6.5867e+00, 0.0),
    3: (-3.6097, 1.9071e-01, -1.893e+00, -2.1829e-01, 8.6873e+00, -1.2632e+01, 2.5601e+00, 0.0),
    4: (-1.6317, 3.5292e-01, -1.7884e+00, -1.3962e+00, 1.1251e+01, -9.2786e+00, 0.0, 0.0),
    5: (-7.4686, 4.5977e-01, -9.2902e-01, 2.1864e+00, -4.3154e+00, 5.9596e+00, 0.0, 0.0),
    6: (-12.598, -2.3096e-01, -2.8377e+00, 1.4534e+01, -3.6434e+01, 3.7382e+01, 2.05e+01, -5.8265e+01),
    7: (-3.9151, -8.4683e-01, 1.2972e+00, -1.5047e+00, 8.3131e-01, 1.6276e+00, -1.5594e+00, 0.0),
    8: (-0.95638, -1.5708e+00, 2.5735e+00, -2.6162e+00, 1.6897e+00, -6.5295e-01, 1.359e-01, -1.1562e-02),
    9: (-4.5366, -6.2828e-01, 9.0508e-01, -9.3589e-01, 6.3633e-01, -2.7145e-01, 6.4125e-02, -6.1269e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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

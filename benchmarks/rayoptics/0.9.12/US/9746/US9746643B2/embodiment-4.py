"""US9746643B2/embodiment-4: miniature camera lens, 5 elements, 4.202 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.202 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3, None),  # 1: stop
    (2.265839504, 0.808, (1.565, 58)),
    (8.690860795, 0.527, None),
    (-14.22889489, 0.631, (1.565, 58)),
    (-3.30202588, 0.271, None),  # 5
    (-0.74193412, 0.248, (1.65, 21.4)),
    (-1.22118858, 0.095, None),
    (2.525585268, 0.942, (1.583, 30.2)),
    (-2.774548403, 0.496, None),
    (-1.98119395, 0.33, (1.583, 30.2)),  # 10
    (15.86829171, 0.5, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.611, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.728787, 4.392605e-02, -6.333093e-03, -7.441343e-03, 3.548797e-03, 8.326414e-04, -1.256193e-03),
    3: (42.22615, -2.062158e-02, -2.351065e-02, 6.071074e-03, -2.670973e-03, -4.372711e-03, 1.537586e-03),
    4: (50.0, -5.859873e-02, -1.252445e-02, -2.37413e-02, 6.261608e-03, 4.237196e-03, -3.182012e-03),
    5: (3.764382, -3.316115e-02, -1.118568e-02, -6.947542e-04, -1.500384e-04, 1.009977e-04, -5.282669e-05),
    6: (-2.910285, -5.589003e-03, 6.168325e-03, -3.262817e-03, -2.666052e-03, -1.629242e-04, 5.81422e-04),
    7: (-4.123579, 1.456808e-02, 1.274874e-03, 4.514663e-04, -1.264821e-03, -1.529002e-04, 3.704809e-04),
    8: (-29.04585, -2.741635e-02, 2.95249e-03, 1.535417e-04, -2.13791e-04, -1.109131e-04, 3.017712e-05),
    9: (-1.199052, 2.313903e-03, 2.012551e-04, 1.209695e-03, 7.308202e-06, -7.127287e-05, 5.157536e-06),
    10: (-0.5274462, 1.518794e-02, -2.417287e-03, 6.902244e-04, 1.230465e-04, -1.462315e-06, -5.829476e-06),
    11: (7.326749, -1.469343e-02, 2.200914e-04, -3.833093e-05, 2.764342e-06, 4.286407e-08, -1.415128e-07),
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

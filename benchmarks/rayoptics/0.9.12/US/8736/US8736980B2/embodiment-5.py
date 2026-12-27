"""US8736980B2/embodiment-5: wide-angle lens, 5 elements, 1.32 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.32 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.154, 0.596, (1.544, 55.9)),  # 1
    (-2.944, 0.29, None),
    (-1.847, 0.373, (1.544, 55.9)),
    (-1.304, -0.033, None),
    (0.0, 0.11, None),  # 5: stop
    (4.983, 0.9, (1.569, 71.3)),
    (-0.703, 0.222, None),
    (-0.317, 0.22, (1.64, 23.3)),
    (-0.902, 0.059, None),
    (0.493, 0.415, (1.544, 55.9)),  # 10
    (1.051, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.147, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.0, 1.38e-01, -5.6063e-02, 1.2138e-02, 1.0209e-02, -7.0825e-03, 1.4671e-03, 0.0),
    2: (-13.626, 5.6659e-01, -7.3169e-01, 9.0924e-01, -1.2692e-01, -6.148e-01, 5.3475e-01, 0.0),
    3: (-17.086, -5.9975e-02, -1.5849e+00, 9.9854e+00, -3.0384e+01, 3.5927e+01, 9.4103e-07, 0.0),
    4: (-16.393, -3.9608e-01, 7.9771e-01, -5.7207e+00, 1.8297e+01, 3.7781e+01, 4.2387e-08, 0.0),
    6: (1.26, 2.2722e-01, -4.6291e-01, -2.5082e+01, 1.946e+02, -6.365e+02, 8.1414e+02, 0.0),
    7: (-8.0068, -2.1604e+00, 7.9862e+00, -2.3178e+01, 3.7184e+01, -3.1348e+01, 1.1321e+01, 0.0),
    8: (-3.5179, -2.6625e+00, 1.7754e+01, -5.675e+01, 9.5795e+01, -8.1161e+01, 2.6092e+01, 1.7335e-02),
    9: (-0.25539, -6.2434e-01, 6.8902e+00, -1.6043e+01, 2.0753e+01, -1.457e+01, 4.3462e+00, 1.0972e-02),
    10: (-6.4318, -2.5858e-02, -4.4515e-01, 8.0335e-01, -8.0619e-01, 4.6936e-01, -1.4224e-01, 0.0),
    11: (-0.76248, -3.1098e-01, -2.0399e-01, 5.889e-01, -6.0362e-01, 3.2544e-01, -9.265e-02, 0.0),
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

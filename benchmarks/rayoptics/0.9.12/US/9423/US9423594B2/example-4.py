"""US9423594B2/example-4: miniature camera lens, 6 elements, 2.11 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.11 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.0554, 1.24, (1.53385, 53.84)),  # 1
    (-4.5277, 0.07, None),
    (0.0, 0.0, None),  # 3: stop
    (1.9864, 0.75, (1.53385, 53.84)),
    (-0.9893, 0.07, None),  # 5
    (-2.2813, 0.26, (1.63351, 23.63)),
    (5.2979, 0.54, None),
    (-0.5389, 0.42, (1.53385, 53.84)),
    (-0.7695, 0.07, None),
    (3.7736, 0.45, (1.53385, 53.84)),  # 10
    (-1.4927, 0.07, None),
    (2.7467, 0.26, (1.53385, 53.84)),
    (1.0183, 0.44, None),
    (0.0, 0.14, (1.51633, 64.14)),
    (0.0, 0.29, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    4: (-25.088037, -4.500402e-02, 6.0598121e-01, -1.350098e+00, 1.4513285e+00, -7.3158146e-01, -3.0900591e+00, 8.2362362e+00, -9.0238581e+00),
    5: (-0.33374128, 1.3937687e-01, -1.597659e-01, 2.9217488e-01, -8.4693807e-01, -4.9072634e-01, 5.8086749e-01, -1.3206638e+00, 4.6313077e+00),
    6: (-7.4078922, 1.6542853e-01, -3.4733935e-01, 2.2127153e-01, -1.0619809e+00, -5.1318314e-01, 1.5771057e+00, -1.8614257e-01, 2.161849e+00),
    7: (-0.53926489, 6.2321388e-02, -2.3048274e-01, 1.1502913e+00, -3.3033575e+00, 3.698283e+00, -1.3015896e+00, -1.5818808e-01, 1.7511632e-01),
    8: (-0.84723564, -1.7276107e-01, 2.3521278e+00, -8.2088291e+00, 1.6999239e+01, -1.7918282e+01, 6.7452369e+00, 3.179395e+00, -2.6594324e+00),
    9: (-1.72160922, -4.1783501e-01, 1.5473441e+00, -4.6689916e+00, 6.6279181e+00, -4.1661269e+00, -3.8733222e-01, 1.8259319e+00, -5.9416076e-01),
    10: (-2.0, -9.8857875e-02, -4.1596538e-02, -2.0895302e-02, -5.0304167e-03, -1.7492526e-03, -1.2115496e-03, -1.5851897e-03, -2.7652043e-03),
    11: (-0.36673294, 1.1621445e-01, 2.9140898e-02, -6.2365182e-03, -2.9629984e-03, -9.3863951e-04, 1.9417265e-04, 5.8842055e-04, 9.5559746e-04),
    12: (-0.53102454, 1.2020272e-01, -1.0903338e+00, 1.2451199e+00, -4.6524554e-01, -1.7516765e-01, 2.2918601e-01, -7.8010402e-02, 8.9912905e-03),
    13: (-10.2945937, 1.675634e-01, -5.1213329e-01, 3.1980335e-01, 1.0391551e-01, -2.5801455e-01, 1.4748335e-01, -3.8874991e-02, 4.3306865e-03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))

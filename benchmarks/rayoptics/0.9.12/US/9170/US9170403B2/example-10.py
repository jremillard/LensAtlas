"""US9170403B2/example-10: miniature camera lens, 5 elements, 3.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.28 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.099, None),  # 1: stop
    (1.60742, 0.332, (1.54488, 54.87)),
    (5.14112, 0.287, None),
    (48.43087, 0.326, (1.63351, 23.63)),
    (3.56748, 0.134, None),  # 5
    (2.07948, 0.329, (1.53391, 55.89)),
    (2.42852, 0.261, None),
    (6.25993, 0.508, (1.54488, 54.87)),
    (-1.82654, 0.905, None),
    (-2.32823, 0.353, (1.53391, 55.89)),  # 10
    (3.04319, 0.38, None),
    (0.0, 0.11, (1.51633, 64.14)),
    (0.0, 0.139, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-0.212828, -1.972e-02, 1.74886e-01, -9.23747e-01, 2.70682e+00, -4.82987e+00, 4.76477e+00, -2.17217e+00, 7.3894e-02),
    3: (20.0132, -4.83421e-03, -6.53693e-02, -4.28517e-02, -2.57307e-01, 7.97305e-01, -1.05394e+00, 3.04954e-01, 3.44287e-02),
    4: (3.00001, 5.95351e-02, -9.51243e-01, 4.35784e+00, -1.32903e+01, 2.31812e+01, -2.24636e+01, 1.04903e+01, -1.43772e+00),
    5: (-24.0298, 8.05309e-02, -1.08441e+00, 3.53342e+00, -7.156e+00, 9.1796e+00, -7.41635e+00, 3.66355e+00, -8.46426e-01),
    6: (-16.3648, -1.48095e-02, -3.18308e-01, -1.11446e-01, 2.59091e+00, -5.56902e+00, 4.98651e+00, -1.74233e+00, 8.80063e-02),
    7: (-0.06884, -1.46539e-01, 3.7559e-01, -2.9345e+00, 7.59209e+00, -1.03648e+01, 7.92363e+00, -3.34864e+00, 6.39841e-01),
    8: (6.66975, 1.64535e-02, -4.05098e-01, 8.24739e-01, -1.65939e+00, 2.23806e+00, -1.63167e+00, 5.05842e-01, -4.41133e-02),
    9: (-6.6503, 2.69419e-02, -1.56533e-01, -2.69217e-01, 1.12715e+00, -1.79314e+00, 1.60756e+00, -7.20757e-01, 1.22997e-01),
    10: (-3.88324, 1.91997e-01, -7.49731e-01, 5.92096e-01, -6.85233e-02, -1.45969e-01, 1.06027e-01, -3.28986e-02, 3.99307e-03),
    11: (-7.0, 1.61954e-01, -5.83937e-01, 5.42837e-01, -2.04071e-01, -7.13147e-03, 3.16763e-02, -1.00401e-02, 1.06901e-03),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

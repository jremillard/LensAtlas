"""US9329363B2/example-6: miniature camera lens, 5 elements, 3.945 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.945 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.053, None),  # 1: stop
    (1.93932, 0.697, (1.54488, 54.87)),
    (-3.6011, 0.1, None),
    (-9.17717, 0.322, (1.63351, 23.63)),
    (3.7372, 0.594, None),  # 5
    (-1.85854, 0.65, (1.54488, 54.87)),
    (-0.82018, 0.1, None),
    (-4.93076, 0.332, (1.63351, 23.63)),
    (-8.82684, 0.108, None),
    (10.81961, 0.25, (1.54488, 54.87)),  # 10
    (1.14012, 0.5, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.838, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    2: (-9.7739282, 2.3706634e-02, 6.9036818e-01, -2.2720787e+00, 3.1618825e+00, -2.2150636e+00, 5.0479132e-01),
    3: (6.9280189, -3.8663853e-02, 4.0415448e-01, -2.7569314e+00, 5.7636455e+00, -5.3165853e+00, 1.8363667e+00),
    4: (18.30731, 4.9038551e-02, 1.460187e-01, -1.2241953e+00, 2.1161395e+00, -1.4335151e+00, 4.1663336e-01),
    5: (-21.000009, 1.7836924e-01, -2.3863464e-01, 5.7783123e-01, -9.7400428e-01, 7.4069802e-01, -1.391003e-01),
    6: (-2.8468914, -8.9579429e-02, -3.063225e-02, 5.2167558e-01, -7.648106e-01, 5.2632734e-01, -1.6886279e-01),
    7: (-3.5915349, -2.538493e-01, 2.4533223e-01, 8.4894622e-02, -2.7766162e-01, 2.7028017e-01, -9.5801957e-02),
    8: (-21.000008, 1.6337874e-01, -3.1965842e-01, 4.0936633e-01, -3.3786679e-01, 1.4568983e-01, -2.4574969e-02),
    9: (8.7523433, 1.7474633e-02, -1.5267353e-01, 3.2051313e-01, -2.8081844e-01, 1.1116018e-01, -1.6374009e-02),
    10: (15.008291, -1.4892748e-01, -8.7562546e-02, 3.1093648e-01, -2.2888442e-01, 7.309942e-02, -8.9269026e-03),
    11: (-5.6510976, -2.9951508e-01, 3.4696055e-01, -1.8441479e-01, 4.7268696e-02, -3.9234996e-03, -3.3412097e-04),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))

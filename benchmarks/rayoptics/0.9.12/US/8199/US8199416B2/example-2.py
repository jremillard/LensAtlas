"""US8199416B2/example-2: wide-angle lens, 4 elements, 2.37 mm, f/2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 2.37 / 2.71

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (-3.237, 2.738, 1.8881),  # 1
    (-3.846, 1.785, None),
    (0.0, 0.152, None),  # 3: stop
    (4.63, 1.644, 1.5182),
    (-1.283, 0.322, None),  # 5
    (-0.543, 0.35, 1.6197),
    (-1.08, 0.204, None),
    (1.705, 1.001, 1.5362),
    (6.681, 0.466, None),
    (0.0, 0.98, 1.5182),  # 10
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-0.6209282, -7.568643e-04, 2.197463e-02, -4.04041e-03, -2.144291e-03, 6.534727e-04, 1.965498e-04, -9.955207e-05, 1.108743e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.1991034, 7.480067e-04, 1.436202e-02, -2.035254e-03, -3.718117e-03, 1.795967e-03, -1.095492e-04, -8.96645e-05, 1.562128e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (3.873214, 1.306421e-02, -1.010688e-01, 1.851256e-01, -7.707076e-02, -2.687145e-01, 8.878449e-02, 4.122155e-01, -2.826414e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-2.865558, -2.834898e-02, -5.454382e-02, 4.881663e-02, 3.73937e-02, -1.474673e-02, -4.600404e-02, -6.066896e-02, 5.907129e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-2.020369, 1.055694e-01, -2.647159e-01, 1.183789e+00, -1.956626e+00, 1.983396e+00, -1.286055e+00, 3.950158e-01, -2.336365e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-5.137743, 4.851837e-02, -4.607722e-01, 1.61666e+00, -2.898379e+00, 3.347715e+00, -2.283308e+00, 8.24183e-01, -1.226029e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-0.5203249, -6.101648e-02, -2.50936e-01, 4.506978e-01, -7.812655e-01, 8.58088e-01, -5.13484e-01, 1.581057e-01, -1.981521e-02, -7.820914e-05, 1.704376e-05, 2.592959e-05, -1.950232e-06, 2.745594e-06, -1.873749e-06, -2.068097e-06, -8.339096e-06, 7.838385e-06, -1.682535e-06),
    9: (5.405598, -3.335572e-02, 3.792617e-02, -3.8599e-02, -1.805688e-02, 2.096171e-02, 3.159489e-03, -3.770028e-03, 4.38945e-05, -5.876164e-04, 3.280376e-04, -2.816624e-05, 7.069365e-05, -2.707815e-05, -9.250297e-06, 7.258008e-06, -2.64004e-06, 8.709286e-07, -1.480388e-07),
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
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
print(json.dumps(out))

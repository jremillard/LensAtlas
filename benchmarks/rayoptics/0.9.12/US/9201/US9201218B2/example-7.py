"""US9201218B2/example-7: miniature camera lens, 5 elements, 4.44 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.44 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (1.4348, 0.42, (1.53391, 55.89)),
    (6.7356, 0.24, None),
    (-21.8698, 0.35, (1.63351, 23.63)),
    (51.4993, 0.32, None),  # 5
    (-3.6863, 0.65, (1.53391, 55.89)),
    (-5.7869, 0.39, None),
    (7.28, 0.39, (1.63351, 23.63)),
    (5.2358, 0.17, None),
    (3.3729, 1.04, (1.53391, 55.89)),  # 10
    (2.1668, 0.49, None),
    (0.0, 0.14, (1.51633, 64.14)),
    (0.0, 0.44, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    2: (-21.052202, -3.2934704e-02, 1.2549619e+00, -2.2727448e+00, 3.6170653e+00, -1.3417695e+01, 3.473026e+01, -1.9836952e+01, -1.2237553e+02, 3.6565522e+02, -4.7669718e+02, 3.1481205e+02, -8.5630502e+01),
    3: (-47.86467, -8.3793525e-03, 3.8863133e-02, 6.0319489e-02, -2.742535e+00, 1.4323307e+01, -3.4470975e+01, 3.5750888e+01, 1.3563711e+00, -2.5673688e+01, -8.0180188e+00, 3.7193524e+01, -1.8163076e+01),
    4: (-10.8056815, 1.2244657e-02, -1.4299773e-01, 6.4492137e-01, -1.2430345e+00, -1.7379588e+00, 1.5378832e+01, -3.7055446e+01, 4.3990984e+01, -1.8470204e+01, -1.5977052e+01, 2.2837857e+01, -8.2302422e+00),
    5: (-85.718445, 2.293785e-02, -3.2462395e-01, 3.0119342e+00, -1.6137402e+01, 5.4335013e+01, -1.1838166e+02, 1.8547671e+02, -2.564377e+02, 3.4822177e+02, -3.7388534e+02, 2.3925331e+02, -6.5034193e+01),
    6: (-25.078735, -6.2332977e-02, 1.4078473e-02, 4.8258299e-01, -3.6966533e+00, 1.850854e+00, 3.0226028e+01, -8.7365699e+01, 8.3200984e+01, 3.0718772e+01, -1.3087509e+02, 1.0352078e+02, -2.8112521e+01),
    7: (-9.0768341, 4.5409696e-02, -3.6068152e-01, 7.6109286e-01, -1.1008364e+00, 9.5193405e-02, 1.1846134e+00, -2.1703192e-01, -1.4765007e+00, 1.0155791e+00, 2.6852802e-01, -4.1170946e-01, 9.2562267e-02),
    8: (-11.047466, 4.8254831e-02, 1.3157022e-01, -1.828691e+00, 8.241037e+00, -2.0821351e+01, 3.0436659e+01, -2.5586515e+01, 1.0049191e+01, 1.4186553e+00, -3.3125487e+00, 1.3406425e+00, -1.8985261e-01),
    9: (0.7200149, 5.4469228e-02, 6.8687904e-03, -4.3219695e-01, 8.7118689e-01, -1.1092652e+00, 7.7200166e-01, -1.1021412e-01, -2.6190422e-01, 2.224687e-01, -7.7848923e-03, 1.1864688e-02, -5.0348182e-04),
    10: (-8.3461556, 8.3715516e-02, -3.7946258e-01, 2.0166795e-01, -3.8217258e-01, 9.8103788e-01, -1.1102309e+00, 6.0748464e-01, -1.0720031e-01, -5.3528397e-02, 3.4457739e-02, -7.461729e-03, 5.9266123e-04),
    11: (-6.8906219, 2.1061834e-01, -1.0671028e+00, 2.3349321e+00, -3.3702934e+00, 3.1230063e+00, -1.7317032e+00, 4.3210171e-01, 9.0077094e-02, -1.0794651e-01, 3.6216676e-02, -5.7946162e-03, 3.7424645e-04),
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

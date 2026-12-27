"""US9952413B2/example-5: wide-angle lens, 7 elements, 2.42 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.42 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.0622, 1.0, (1.755, 52.32)),  # 1
    (6.7259, 1.5017, None),
    (6.6866, 1.0, (1.53112, 55.3)),
    (1.8301, 2.5, None),
    (7.6342, 2.0, (1.85478, 24.8)),  # 5
    (-67.5865, 2.0, None),
    (0.0, 0.2, None),  # 7: stop
    (-6.4171, 1.0, (1.6336, 23.61)),
    (71.6294, 0.2, None),
    (7.804, 2.0132, (1.59522, 67.73)),  # 10
    (-4.8544, 0.2137, None),
    (6.4774, 2.5, (1.53112, 55.3)),
    (-3.0735, 0.2, None),
    (-3.3285, 0.9, (1.6336, 23.61)),
    (-10.6162, 2.9836, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-7.1221226, -9.7811799e-04, -2.6752819e-04, -2.4386571e-05, 4.3274089e-06, 1.2408224e-06, -5.2641702e-10, -2.2722179e-08, 3.6344497e-10),
    4: (-1.048389472, -8.3825254e-04, -4.7098756e-05, -9.4237684e-06, -8.033556e-06, -1.9164762e-06, -7.4247823e-08, -2.341452e-08, -4.3160397e-09),
    8: (7.9545563, 7.9140289e-05, -1.2242874e-04, -1.0937301e-04, 1.6152833e-04, 6.9897384e-05, -4.5662175e-05, 3.6916279e-05, 9.7413226e-05),
    9: (-5.0423074, -5.3008458e-06, 2.3425098e-04, 1.3827079e-04, 7.1873014e-05, 2.0386805e-05, 3.3914446e-05, 1.023758e-05, 6.9420338e-06),
    12: (-0.1632262, -2.317203e-04, -8.4347407e-05, 3.6180041e-05, 1.4005289e-05, 3.0198551e-06, 7.3940101e-07, 1.6383867e-07, -5.8351537e-09),
    13: (-1.83333103, -2.0965683e-04, 4.9740707e-04, 1.3595643e-04, -1.5893855e-05, -7.6759626e-06, -1.2357959e-07, 2.3641332e-07, 3.7915926e-08),
    14: (-0.69209818, 2.0388258e-03, 2.3139568e-04, 5.9940472e-05, 1.4283623e-05, 3.8912032e-06, -5.2717767e-07, -2.4490944e-07, -9.1118471e-08),
    15: (-11.000009, 1.8307524e-03, 6.8416248e-04, 9.049249e-05, -6.692684e-06, -7.9462036e-06, 4.518042e-06, 9.8838275e-07, 8.1505374e-08),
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
print(json.dumps(out))

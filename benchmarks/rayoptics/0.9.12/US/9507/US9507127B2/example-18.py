"""US9507127B2/example-18: camera lens, 7 elements, 4.88 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.88 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.0101, 0.9, (1.5891, 61.1)),  # 1
    (3.8928, 2.8, None),
    (-32.6406, 3.5, (1.9037, 31.3)),
    (-12.001, 0.3, None),
    (13.5021, 2.0, (1.5316, 55.5)),  # 5
    (-19.5434, 0.2, None),
    (0.0, 0.7499, None),  # 7: stop
    (-7.3027, 1.0, (1.6335, 23.6)),
    (932.6397, 0.6, None),
    (-88.0895, 2.8, (1.5316, 55.5)),  # 10
    (-6.926, 0.1072, None),
    (5.7834, 3.8224, (1.5891, 61.1)),
    (-8.4157, 0.88, None),
    (-4.9164, 0.8503, (1.6335, 23.6)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.78448, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (0.0000191, -5.3929568e-04, -4.8003271e-06, -2.312933e-06, -3.1395129e-08, 3.0143802e-09, 1.3747862e-09, 6.9637809e-10, -5.0255229e-11, -2.6726581e-13),
    6: (0.2314022, -5.1599618e-04, -1.4241048e-04, 1.4964013e-06, 4.5038888e-07, 9.5286771e-08, 8.9328604e-09, -1.647033e-09, -7.200517e-11, 9.8925896e-12),
    8: (-0.89575344, 3.8092916e-03, -3.0717207e-04, 1.0097921e-05, 1.386246e-06, 9.6808818e-08, -2.2174664e-08, -1.0545713e-09, 4.7715814e-10, -4.2828236e-11),
    9: (-1.0, 5.1974965e-03, 2.5896987e-04, 1.7040731e-06, 3.0740978e-07, -2.6007116e-08, -8.9270693e-09, 2.2729822e-10, -1.7260353e-11, -8.222886e-12),
    10: (0.0, 1.638869e-03, 3.7618132e-04, -1.9271569e-05, -6.0763124e-07, -2.5104605e-08, 9.30047e-10, -4.392813e-11, 7.6645482e-11, -2.4700539e-12),
    11: (-1.20213197, -6.7130128e-04, -1.4394891e-05, -4.1454595e-06, -3.9507558e-08, -2.6740996e-09, -9.805846e-10, -4.6056212e-11, -1.7198932e-12, 1.3199752e-12),
    14: (-3.9781838, -5.7381676e-03, 6.0351652e-05, -7.0558944e-07, -4.0513488e-07, 5.9318259e-08, 2.0517587e-08, -2.7109014e-09, 6.5287256e-11, 4.3013196e-12),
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

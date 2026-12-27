"""US9671594B2/example-6: camera lens, 9 elements, 38.656 mm, f/2.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 38.656 / 2.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.99961, 2.55, (1.883, 40.76)),  # 1
    (152.86689, 0.125, None),
    (31.02574, 4.01, (1.755, 52.32)),
    (-382.78662, 1.0, (1.89286, 20.36)),
    (96.61837, 2.871, None),  # 5
    (123.5521, 0.825, (1.72916, 54.68)),
    (27.77747, 10.386, None),
    (0.0, 4.093, None),  # 8: stop
    (-61.67046, 2.649, (1.61881, 63.85)),
    (-26.67331, 0.2, None),  # 10
    (-24.96065, 4.51, (1.7725, 49.6)),
    (-10.33061, 1.06, (1.60342, 38.03)),
    (19.99604, 7.75, (1.7725, 49.6)),
    (-19.99666, 5.52, None),
    (-15.86251, 1.325, (1.51633, 64.06)),  # 15
    (-249.99776, 8.05, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.788, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    9: (-1.04748686, 1.365644e-18, -9.2232401e-05, 4.6578346e-05, -7.6095991e-05, 5.5205671e-05, -1.8720673e-05, 1.0342205e-06, 1.196284e-06, -3.0563353e-07, -4.9570785e-09, 1.1213267e-08, -1.0640885e-09, -1.3044394e-10, 2.5931141e-11, -2.9706453e-13, -1.7462708e-13, 1.0209571e-14, -7.924507e-17),
    10: (-0.54007933, 3.7072311e-18, 6.5185197e-06, 6.270174e-05, -1.372697e-04, 1.0203442e-04, -3.4462121e-05, 3.3297995e-06, 1.1485396e-06, -3.2291578e-07, 9.852565e-10, 8.2491549e-09, -6.0556289e-10, -9.7020405e-11, 1.1454255e-11, 5.2166457e-13, -8.8520926e-14, -9.005237e-16, 2.5285279e-16),
    15: (-2.6703883, 0.0, 6.5783777e-04, -5.9410516e-04, 9.3761464e-05, 2.5190967e-05, -8.7675988e-06, -8.7610764e-09, 2.8316235e-07, -2.2396999e-08, -4.2941833e-09, 6.1764997e-10, 2.6044895e-11, -7.615704e-12, 6.8849306e-14, 4.5873075e-14, -1.6077058e-15, -1.0946814e-16, 5.5497167e-18),
    16: (9.635854, -3.805389e-18, 1.2321625e-03, -1.0047033e-03, 2.433656e-04, -1.7764982e-06, -8.586564e-06, 1.0216975e-06, 9.6173168e-08, -2.4354091e-08, 7.2589069e-11, 2.6554252e-10, -1.1225679e-11, -1.4690814e-12, 1.0208724e-13, 3.502003e-15, -3.6092739e-16, -1.282766e-18, 3.8725216e-19),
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

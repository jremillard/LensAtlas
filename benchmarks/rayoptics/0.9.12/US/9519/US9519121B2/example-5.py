"""US9519121B2/example-5: wide-angle lens, 5 elements, 1.025 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.025 / 2.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.42525, 0.79999, (1.7725, 49.6)),  # 1
    (2.6, 1.61201, None),
    (-1.85939, 0.59999, (1.53391, 55.89)),
    (1.35415, 0.50001, None),
    (1.09982, 1.43438, (1.61399, 25.53)),  # 5
    (10854.61951, 0.05602, None),
    (0.0, 0.21808, None),  # 7: stop
    (-11108.3856, 1.45105, (1.53391, 55.89)),
    (-0.95256, 0.15, None),
    (-2.0, 0.3, (1.61399, 25.53)),  # 10
    (-3.0, 1.35861, None),
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 0.01444, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.5023181e-01, -9.3932493e-02, 1.2561983e-02, 3.2154938e-04, -2.8048147e-03, 1.4662788e-03, 2.38506e-04, -8.5493146e-05, -2.8221934e-05, -1.2764814e-05, -6.9990205e-06, 1.263793e-06, 5.9308163e-07, 1.6566148e-07, -3.8857669e-07, -1.4021023e-07, -3.0967425e-10, 1.0406166e-07),
    4: (-1.0, 4.0321693e-01, -5.2466238e-01, 3.6325129e-01, 3.3530135e-01, -2.8958788e-01, -2.5192183e-01, -2.7470282e-04, 2.939285e-01, 9.1200029e-02, 3.7636025e-02, -7.1301313e-02, -9.111057e-02, -7.3470329e-02, -1.4870339e-02, 6.3179927e-02, -1.1058867e-02, 5.1120641e-02, -3.0855002e-02),
    5: (-1.0, 9.9931396e-02, -2.3934166e-01, 3.2114874e-01, -1.7237073e-02, -2.656535e-01, 3.4887488e-01, -6.8708574e-02, -3.8460952e-02, 8.1726527e-02, -4.9004431e-02, -1.7460284e-01, 5.1043026e-02, 8.6442578e-03, 3.6831358e-02, 8.9751309e-02, 4.3668094e-02, -1.9198279e-02, -6.8316937e-02),
    6: (-1.0, -2.2403821e-02, 2.4201267e-01, -5.5690005e-01, 1.0985354e-01, 2.8073053e+00, -1.5637199e+00, -4.5714611e+00, -4.6275436e+00, 1.7635608e+01, 9.7256466e+00, 1.1742591e-01, -9.2748988e+00, -7.188009e+01, -6.2246286e+01, -1.1794938e+02, 6.5664446e+02, -2.3634654e+02, -1.8934371e+02),
    8: (-1.0, -2.7988714e-02, 4.3176199e-01, -5.8120499e+00, 2.5141262e+01, -5.712804e+01, 9.8047656e+01, -2.8733452e+02, 7.0022843e+02, 4.1438722e+02, -6.3600851e+03, 1.1646933e+04, -4.4109953e+03, 4.6015339e+03, -3.2767135e+04, 1.7345852e+04, 7.362087e+04, -1.0558476e+05, 4.1132977e+04),
    9: (-1.0, 1.0803724e-01, -7.6109474e-01, 2.437499e+00, -3.8691072e+00, 1.8638788e+00, 8.8796132e-01, 1.0926699e+00, -1.5884958e+00, -4.6631212e+00, 6.5151047e+00, -1.5934009e+00, 1.3844643e-02, -6.2599934e-01, -1.9502706e-02, -3.5136207e-01, 6.966863e-01, -1.7372199e-01, -3.7382851e-02),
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

"""US9069154B2/example-3: wide-angle lens, 12 elements, 1 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.40685, 0.69838, (1.491, 57.58)),  # 1
    (4.02062, 2.35611, None),
    (9.09031, 0.43949, (1.70154, 41.24)),
    (2.57109, 1.32108, None),
    (-217.54041, 0.3225, (1.71299, 53.87)),  # 5
    (2.3158, 2.24074, None),
    (5.14893, 1.08266, (1.64769, 33.79)),
    (-46.72931, 0.72994, None),
    (3.32718, 0.59924, (1.51742, 52.43)),
    (-6.22396, 0.75385, None),  # 10
    (0.0, -0.21063, None),  # 11: stop
    (-3.27422, 0.45675, (1.83481, 42.73)),
    (5.68331, 0.01442, None),
    (2.79808, 0.94086, (1.68893, 31.07)),
    (-2.93453, 0.01441, None),  # 15
    (-7.98237, 0.02162, (1.525, 53)),
    (-4.75878, 0.23043, (1.51633, 64.14)),
    (-2.81917, 0.01443, None),
    (-4.6734, 0.4302, (1.48749, 70.23)),
    (-1.59966, 0.01442, None),  # 20
    (-1.92149, 0.17297, (1.80518, 25.42)),
    (2.78255, 0.94834, (1.497, 81.54)),
    (-1.98237, 2.67233, None),
    (0.0, 0.15135, (1.51633, 64.14)),
    (0.0, 0.16071, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.4334836, 1.031037e-03, 2.0003838e-03, -2.0740629e-05, -6.9900363e-05, 3.5161937e-07, 2.2232769e-06, -5.1978151e-08, 5.4134423e-08, -2.2605146e-08, 2.3284958e-09, 5.1233179e-11, -1.5472435e-10, 4.5874587e-11, -3.8050398e-12),
    2: (-0.83980283, 9.2934761e-04, 1.5776029e-03, 4.4658004e-06, -5.995005e-05, 2.0900846e-07, -5.3415354e-06, 2.4204738e-08, 1.3608183e-07, 9.2563205e-09, -1.1734975e-09, -2.7159832e-11, -5.059078e-11, -9.2891584e-12, 3.347386e-12),
    16: (-8.1878967, -8.2146326e-03, -4.1941707e-02, -6.4085479e-02, 5.7503734e-02, -1.7277512e-02, -3.594154e-02, -4.226056e-03, 3.7596886e-02, -5.0033081e-03, -1.2043889e-02, -3.7172159e-03, 5.20473e-03, 8.9618892e-03, -1.0653366e-02),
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

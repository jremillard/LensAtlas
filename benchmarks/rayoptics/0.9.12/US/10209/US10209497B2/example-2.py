"""US10209497B2/example-2: wide-angle lens, 8 elements, 2.354 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.354 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.39276, 1.014, (1.79208, 38.78)),  # 1
    (3.43523, 1.013, None),
    (18.91385, 0.563, (1.53112, 55.3)),
    (3.68221, 2.359, None),
    (-27.33371, 0.676, (1.59282, 68.62)),  # 5
    (3.79844, 0.219, None),
    (4.40991, 2.254, (1.883, 40.76)),
    (-14.10456, 2.337, None),
    (0.0, 0.225, None),  # 9: stop
    (8.0425, 1.36, (1.53112, 55.3)),  # 10
    (-2.70028, 0.225, None),
    (-4.65731, 0.563, (1.77445, 26.28)),
    (22.47945, 0.479, None),
    (6.63617, 2.226, (1.497, 81.54)),
    (-3.47707, 0.225, None),  # 15
    (-8.76243, 1.014, (1.6336, 23.61)),
    (-32.88801, 3.023, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 7.8080107e-18, 5.5687585e-02, -1.845158e-02, -2.1880367e-03, 2.1341449e-03, 4.7023226e-05, -1.6148133e-04, -3.5969531e-06, 1.0028374e-05, -1.0714703e-06),
    4: (-2.917548, 2.932014e-03, 5.4882865e-02, 1.7516449e-03, -1.5484078e-02, 3.1566075e-03, 2.9433974e-03, -1.306899e-03, -8.5059608e-05, 1.0919769e-04, -1.3417545e-05),
    10: (0.0, 1.7738518e-17, -2.3126926e-03, -1.9640344e-02, 1.7714272e-02, 2.7718557e-03, -1.446244e-02, 1.1878606e-03, 3.8272484e-03, 8.2073419e-04, -1.2845565e-03),
    11: (0.0, -4.510094e-17, 4.9373355e-03, 1.8761674e-03, -1.8277235e-02, 1.7899525e-02, 1.9985085e-03, -1.3523877e-02, 5.6422038e-03, 9.2775428e-04, -7.3575824e-04),
    16: (0.0, 2.1353475e-18, -5.8928639e-03, 5.8042308e-04, -4.9606302e-04, -1.9847574e-03, 4.6209814e-04, 3.0100961e-04, -1.2492274e-04, -1.4894502e-05, 8.8559569e-06),
    17: (0.0, -5.4825378e-19, 2.3508336e-03, 1.2108857e-03, -1.6240194e-03, -9.0033297e-04, 2.4955003e-04, 1.4830458e-04, -3.2544388e-05, -8.8063785e-06, 2.1372283e-06),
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

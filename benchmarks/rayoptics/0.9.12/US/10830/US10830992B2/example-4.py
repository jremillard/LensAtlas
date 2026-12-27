"""US10830992B2/example-4: zoom lens, 17 elements, 18.562 to 194.405 mm, f/3.61 to 6.51. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d23, d26, d28, d30
    1: (18.562, 3.61, 0.8, 23.482, 1.429, 3.445, 1.56, 19.547),
    2: (68.444, 5.53, 26.019, 4.156, 8.474, 10.757, 9.159, 17.578),
    3: (194.405, 6.51, 55.209, 1.406, 2.459, 11.964, 21.872, 28.771),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    6: (0.0, 1.4872458e-20, 1.4293606e-05, -7.6243133e-08, -4.2898093e-08, 3.5373115e-09, -1.433025e-10, -3.4679e-12, 4.9657578e-13, 0.0, 0.0),
    15: (0.0, -1.5791748e-19, 2.628917e-05, -2.7829674e-06, 5.1250899e-08, 1.1726524e-07, -8.7067361e-09, -4.8315943e-10, 4.0422146e-11, 0.0, 0.0),
    16: (0.0, 7.8958738e-20, 6.8586051e-05, -3.6000591e-06, 5.3894761e-07, 6.9479853e-08, -6.9900114e-09, -2.876374e-10, 2.3285042e-11, 0.0, 0.0),
    22: (0.0, -5.9219054e-20, -6.9532205e-05, 6.8042964e-06, -5.7873869e-07, -2.7316586e-08, 8.3795341e-09, -1.0053801e-10, -4.1478234e-11, 7.0783164e-13, 7.411449e-14),
    23: (0.0, -3.9479369e-20, 8.9556622e-06, 8.7459941e-06, -8.8567872e-07, -1.8628087e-08, 9.7387874e-09, -3.3602579e-10, -6.3837227e-12, 1.8603707e-12, -1.1884796e-13),
    27: (0.0, -4.3368087e-20, -1.2945188e-04, 1.0229474e-05, 1.6185768e-06, -1.9338886e-07, -1.2599121e-08, 7.6038947e-10, 2.8909648e-11, 0.0, 0.0),
    28: (0.0, 0.0, -1.1219871e-04, 6.5487738e-06, 1.8009706e-06, -1.9588467e-07, -1.1267627e-08, 1.0637196e-09, 2.806186e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d23, d26, d28, d30):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (84.75133, 1.5, (1.738, 32.33)),  # 1
        (52.84624, 7.075, (1.497, 81.61)),
        (958.80303, 0.15, None),
        (54.96431, 5.179, (1.497, 81.61)),
        (227.11481, d5, None),  # 5
        (75.17995, 0.2, (1.51876, 54.04)),
        (59.06751, 1.4, (1.834, 37.21)),
        (13.71704, 7.788, None),
        (-22.1276, 0.71, (1.51742, 52.43)),
        (21.83549, 4.497, (1.84666, 23.78)),  # 10
        (-60.71171, 1.601, None),
        (-20.32028, 0.7, (1.83481, 42.74)),
        (-44.87909, d13, None),
        (0.0, 0.8, None),  # 14: stop
        (18.16669, 3.0, (1.68948, 31.02)),  # 15
        (170.88517, 0.15, None),
        (20.03989, 4.685, (1.48749, 70.24)),
        (-25.36075, 0.15, None),
        (-71.95304, 0.6, (1.85025, 30.05)),
        (10.95195, 3.189, (1.48749, 70.24)),  # 20
        (21.95796, 2.0, None),
        (15.75973, 5.14, (1.497, 81.61)),
        (-22.63864, d23, None),
        (66.44848, 2.26, (1.80809, 22.76)),
        (-47.06499, 0.6, (1.83481, 42.74)),  # 25
        (17.10792, d26, None),
        (-57.72176, 1.0, (1.53409, 55.87)),
        (-366.83956, d28, None),
        (-113.50432, 3.597, (1.48749, 70.24)),
        (-29.29827, d30, None),  # 30
        (0.0, 2.85, (1.54763, 54.99)),
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))

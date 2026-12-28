"""US11815661B2/embodiment-6: miniature camera lens, 9 elements, 6.76 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.76 / 1.86
HALF_FIELD = 41.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.785, None),  # 1: stop
    (2.505, 0.933, (1.545, 56.1)),
    (17.92, 0.041, None),
    (12.455, 0.251, (1.646, 21.9)),
    (5.018, 0.479, None),  # 5
    (16.677, 0.259, (1.686, 18.4)),
    (12.855, 0.165, None),
    (-491.876, 0.429, (1.544, 56)),
    (-43.516, 0.172, None),
    (333.211, 0.469, (1.544, 56)),  # 10
    (-7.099, 0.066, None),
    (-7.891, 0.363, (1.554, 35)),
    (21.604, 0.502, None),
    (6.624, 0.532, (1.548, 39.2)),
    (8.003, 0.232, None),  # 15
    (3.262, 0.53, (1.544, 56)),
    (8.204, 0.912, None),
    (-6.658, 0.593, (1.544, 56)),
    (4.8, 0.0, None),
    (0.0, 0.5, None),  # 20
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.297, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.42514, 3.6413e-03, 4.4101e-03, -4.7617e-03, 3.77e-03, -1.6575e-03, 3.9405e-04, -4.0174e-05, 0.0, 0.0),
    3: (-42.798, -1.8837e-02, 3.1865e-02, -2.4109e-02, 1.145e-02, -3.3676e-03, 5.5462e-04, -3.9948e-05, 0.0, 0.0),
    4: (4.7007, -2.8574e-02, 4.112e-02, -2.8055e-02, 1.2056e-02, -2.838e-03, 2.9313e-04, 0.0, 0.0, 0.0),
    5: (5.9287, -1.8532e-02, 1.7663e-02, -1.2143e-02, 6.0962e-03, -1.6337e-03, 2.0963e-04, 0.0, 0.0, 0.0),
    6: (-1.9943, -3.0235e-02, -8.7917e-04, 3.1668e-03, -1.4812e-04, 9.7768e-05, -8.782e-05, 0.0, 0.0, 0.0),
    7: (28.002, -2.2983e-02, -6.3157e-03, 3.4971e-03, 1.9787e-03, -9.5712e-04, 1.1995e-04, 0.0, 0.0, 0.0),
    8: (-1.0, 6.6636e-03, -1.8528e-02, 1.3463e-02, -1.4718e-02, 1.2435e-02, -6.1043e-03, 1.5963e-03, -1.6778e-04, 0.0),
    9: (-1.0, 5.9346e-03, -3.0748e-02, 2.397e-02, -1.4117e-02, 5.6237e-03, -1.5411e-03, 2.9551e-04, -2.6993e-05, 0.0),
    10: (50.0, 4.8149e-03, -3.274e-02, 3.0366e-03, 1.5502e-02, -1.3653e-02, 5.8386e-03, -1.3631e-03, 1.6491e-04, -8.1195e-06),
    11: (5.3774, 7.172e-02, -9.1574e-02, 4.8857e-02, -1.5815e-02, 3.6734e-03, -6.1805e-04, 6.4632e-05, -2.9962e-06, 0.0),
    12: (6.2543, 3.1357e-02, -6.0454e-02, 4.4067e-02, -1.8843e-02, 5.1562e-03, -8.7339e-04, 8.1885e-05, -3.2066e-06, 0.0),
    13: (-99.0, -4.4985e-02, 5.5609e-03, 6.7002e-03, -4.7063e-03, 1.3455e-03, -1.803e-04, 8.6209e-06, 3.0349e-07, -3.1338e-08),
    14: (-7.3505, -5.0216e-03, -8.7827e-03, 3.3292e-03, -6.8254e-04, 3.3296e-06, 1.769e-05, -2.1275e-06, 7.526e-08, 0.0),
    15: (-47.225, -1.3526e-02, -3.7735e-03, 1.8173e-03, -2.929e-04, -3.6305e-05, 2.0012e-05, -2.824e-06, 1.7454e-07, -4.0843e-09),
    16: (-1.1384, -3.112e-02, -1.4005e-03, -7.2103e-04, 7.365e-04, -1.8641e-04, 2.2754e-05, -1.4741e-06, 4.8528e-08, -6.3461e-10),
    17: (-9.9143, 9.6782e-03, -1.2874e-02, 3.278e-03, -3.7476e-04, 1.0661e-05, 1.8224e-06, -2.0235e-07, 8.2071e-09, -1.239e-10),
    18: (0.0000000000000000015179, -4.1954e-02, 1.1212e-02, -1.8167e-03, 2.0362e-04, -1.4909e-05, 6.8503e-07, -1.8767e-08, 2.74e-10, -1.5701e-12),
    19: (-1.0, -4.6329e-02, 1.019e-02, -1.4811e-03, 1.2679e-04, -5.7602e-06, 8.0254e-08, 3.8986e-09, -1.7613e-10, 2.0931e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))

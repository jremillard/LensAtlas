"""US11782241B2/table-7: miniature camera lens, 8 elements, 5.658 mm, f/1.763. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.658 / 1.763
HALF_FIELD = 40.1455

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.805, 0.55, (1.546, 56.093)),  # 1
    (3.353, 0.037, None),
    (2.95, 0.615, (1.546, 56.093)),
    (1993.359, 0.058, None),
    (7.628, 0.23, (1.678, 19.236)),  # 5: stop
    (3.611, 0.571, None),
    (-45.702, 0.469, (1.546, 56.093)),
    (-10.521, 0.171, None),
    (-5.176, 0.359, (1.678, 19.236)),
    (-6.808, 0.429, None),  # 10
    (4.181, 0.41, (1.546, 56.093)),
    (4.594, 0.301, None),
    (3.06, 0.514, (1.546, 56.093)),
    (8.01, 0.611, None),
    (26.705, 0.46, (1.546, 56.093)),  # 15
    (2.357, 0.205, None),
    (0.0, 0.21, (1.518, 64.197)),
    (0.0, 0.69, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.408912, -7.273e-03, -2.594e-03, -3.542e-03, 3.3818e-03, -3.504e-03, 2.3259e-03, -8.29e-04, 1.502e-04, -1.1e-05),
    2: (-19.9582, -9.254e-03, -7.1565e-02, 9.22079e-02, -5.7488e-02, 1.96434e-02, -3.119e-03, -1.07e-04, 1.126e-04, -1.17e-05),
    3: (-0.144527, -4.5999e-02, -1.3264e-02, 3.65527e-02, -3.455e-03, -1.7946e-02, 1.45078e-02, -5.478e-03, 1.0797e-03, -9.08e-05),
    4: (99.0, 2.47028e-02, -3.05e-02, 2.05204e-02, 3.062e-04, -1.2189e-02, 1.04308e-02, -4.205e-03, 8.284e-04, -6.38e-05),
    5: (15.665257, -2.0323e-02, -1.3659e-02, 7.9119e-03, 1.78468e-02, -2.9738e-02, 2.19986e-02, -8.856e-03, 1.8464e-03, -1.55e-04),
    6: (3.6850001, -3.6649e-02, 5.9625e-03, 1.559e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-96.34693, -2.5246e-02, -1.221e-03, -3.0845e-02, 4.94988e-02, -4.9972e-02, 3.05359e-02, -1.0614e-02, 1.8981e-03, -1.29e-04),
    8: (34.75155, -1.968e-02, -7.02e-04, -3.9947e-02, 6.61277e-02, -6.8862e-02, 4.55339e-02, -1.7611e-02, 3.6016e-03, -3e-04),
    9: (7.6290729, -2.7504e-02, 1.56113e-02, -4.4255e-02, 6.79394e-02, -6.4842e-02, 4.08933e-02, -1.5709e-02, 3.2484e-03, -2.75e-04),
    10: (6.3695709, -4.2515e-02, 1.68972e-02, -2.3621e-02, 2.63251e-02, -1.685e-02, 6.9388e-03, -1.866e-03, 2.939e-04, -2e-05),
    11: (-39.58882, 3.32075e-02, -1.6432e-02, -6.66e-04, 3.3537e-03, -1.777e-03, 5.034e-04, -8.48e-05, 7.842e-06, -2.99e-07),
    12: (-38.90965, 3.1958e-03, 8.7269e-03, -9.573e-03, 3.9155e-03, -9.31e-04, 1.34e-04, -1.14e-05, 5.202e-07, -9.92e-09),
    13: (-5.934607, 1.41147e-02, -3.1141e-02, 1.31367e-02, -3.344e-03, 3.951e-04, 2.171e-06, -5.08e-06, 4.439e-07, -1.22e-08),
    14: (3.6920397, 6.64134e-02, -6.7901e-02, 2.97177e-02, -8.564e-03, 1.6245e-03, -1.96e-04, 1.445e-05, -5.9e-07, 1.025e-08),
    15: (14.522746, -6.0645e-02, -1.095e-03, 4.7809e-03, -1.127e-03, 1.348e-04, -9.69e-06, 4.258e-07, -1.06e-08, 1.146e-10),
    16: (-1.019966, -9.7768e-02, 2.6661e-02, -6.299e-03, 1.205e-03, -1.65e-04, 1.488e-05, -8.21e-07, 2.506e-08, -3.23e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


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

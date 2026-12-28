"""US12455434B2/example-5: miniature camera lens, 8 elements, 7.168 mm, f/2.12. RayOptics 0.9.12.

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
EPD = 7.168 / 2.12
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25, None),  # 1: stop
    (2.687, 0.74, (1.544, 56.44)),
    (7.858, 0.065, None),
    (3.88, 0.32, (1.671, 19.24)),
    (2.778, 0.095, None),  # 5
    (5.896, 0.622, (1.544, 56.44)),
    (38.596, 0.583, None),
    (-12.339, 0.35, (1.544, 56.44)),
    (-22.222, 0.381, None),
    (-14.557, 0.538, (1.68, 18.42)),  # 10
    (-13.248, 0.341, None),
    (-9.565, 0.445, (1.535, 55.69)),
    (-36.19, 0.03, None),
    (7.074, 0.513, (1.535, 55.69)),
    (6.091, 0.142, None),  # 15
    (2.436, 0.914, (1.535, 55.69)),
    (2.048, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.362, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.802561, 2.601075e-03, 4.771387e-03, -1.069115e-04, -6.511732e-03, 8.256617e-03, -4.948612e-03, 1.612754e-03, -2.736759e-04, 1.864065e-05),
    3: (0.0, -2.235104e-02, 4.617879e-02, -3.557271e-02, 8.87987e-03, 8.248604e-03, -8.514185e-03, 3.501415e-03, -7.277813e-04, 6.192031e-05),
    4: (-1.203348, -4.535355e-02, 5.209794e-02, -4.240084e-02, 1.404965e-02, 6.572177e-03, -8.382766e-03, 3.498557e-03, -7.034227e-04, 5.663934e-05),
    5: (-3.477405, -4.964977e-03, 1.597315e-02, -3.360037e-02, 5.842123e-02, -6.361378e-02, 4.27469e-02, -1.699102e-02, 3.632643e-03, -3.221088e-04),
    6: (0.0, 2.166709e-02, -1.636778e-02, 3.066174e-02, -2.187432e-02, 3.281816e-03, 6.562018e-03, -4.803754e-03, 1.311783e-03, -1.293102e-04),
    7: (0.0, -4.240536e-03, 2.848283e-02, -5.755659e-02, 7.220839e-02, -5.141811e-02, 1.90862e-02, -2.154113e-03, -6.568411e-04, 1.640267e-04),
    8: (0.0, -4.35596e-02, 2.820024e-03, -1.181471e-02, 1.451666e-02, -9.419622e-03, 1.163226e-03, 2.099557e-03, -1.168498e-03, 1.901145e-04),
    9: (0.0, -5.358452e-02, 1.129669e-02, -8.312103e-03, -6.749364e-03, 1.904158e-02, -1.666921e-02, 7.497979e-03, -1.742969e-03, 1.663862e-04),
    10: (-318.8763, -7.137777e-02, 4.155293e-02, -1.874026e-02, -1.010014e-03, 7.032486e-03, -3.999041e-03, 1.006102e-03, -1.035134e-04, 8.940844e-07),
    11: (-218.747, -6.899812e-02, 4.949337e-02, -2.658767e-02, 4.936271e-03, 3.374756e-03, -2.486487e-03, 6.956062e-04, -9.303892e-05, 4.910782e-06),
    12: (-29.25338, 2.603867e-02, 4.735942e-04, -1.352348e-02, 7.966294e-03, -2.655746e-03, 5.717121e-04, -8.10144e-05, 6.692591e-06, -2.723377e-07),
    13: (130.4089, 1.291264e-04, 1.59888e-02, -1.00278e-02, 2.418218e-03, -2.285486e-04, -1.646949e-05, 6.100186e-06, -5.540012e-07, 1.747859e-08),
    14: (0.2252207, -2.397665e-02, 1.010309e-02, -6.598016e-03, 2.21889e-03, -4.584929e-04, 5.899275e-05, -4.4873e-06, 1.835352e-07, -3.144673e-09),
    15: (0.8198137, -2.016763e-03, -2.063348e-03, -1.543275e-03, 7.341264e-04, -1.543802e-04, 1.813716e-05, -1.2089e-06, 4.268659e-08, -6.193376e-10),
    16: (-1.167918, -1.024014e-01, 3.079071e-02, -7.603352e-03, 1.256655e-03, -1.310144e-04, 8.55104e-06, -3.398228e-07, 7.546449e-09, -7.225654e-11),
    17: (-4.284976, -5.146347e-02, 1.290621e-02, -2.66639e-03, 3.707358e-04, -3.272501e-05, 1.818582e-06, -6.209867e-08, 1.196029e-09, -9.929291e-12),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

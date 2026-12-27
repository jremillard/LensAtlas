"""US11867881B2/embodiment-1: miniature camera lens, 9 elements, 7.762 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.762 / 2
HALF_FIELD = 41.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.63, None),  # 1: stop
    (3.002, 0.374, (1.5444, 55.82)),
    (3.595, 0.366, None),
    (6.214, 0.28, (1.6449, 22.54)),
    (6.358, 0.111, None),  # 5
    (6.858, 0.376, (1.5444, 55.82)),
    (7.449, 0.105, None),
    (6.369, 0.793, (1.5444, 55.82)),
    (-12.847, 0.1, None),
    (19.536, 0.26, (1.6359, 23.82)),  # 10
    (7.266, 0.78, None),
    (66.824, 0.276, (1.6153, 25.94)),
    (48.396, 0.444, None),
    (13.384, 0.623, (1.661, 20.53)),
    (4.983, 0.405, None),  # 15
    (3.416, 1.347, (1.5661, 37.71)),
    (30.132, 1.492, None),
    (-4.89, 0.892, (1.5661, 37.71)),
    (11.671, 0.313, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.76981, 1.1548e-03, 8.4255e-04, -1.1284e-03, 1.2396e-03, -7.929e-04, 2.9282e-04, -6.3093e-05, 7.3507e-06, -3.7352e-07),
    3: (-0.51311, -1.3887e-03, -2.5978e-03, 3.251e-03, -2.727e-03, 1.6513e-03, -6.5357e-04, 1.5456e-04, -1.9196e-05, 9.2876e-07),
    4: (7.3297, -8.649e-03, -1.2123e-02, 1.0468e-02, -5.3117e-03, 1.6888e-03, -2.8438e-04, 3.3987e-06, 6.8453e-06, -7.8456e-07),
    5: (-9.4494, 3.2333e-02, -6.7462e-02, 6.7608e-02, -4.0644e-02, 1.581e-02, -4.0319e-03, 6.5831e-04, -6.3351e-05, 2.7944e-06),
    6: (9.7594, 3.0566e-02, -6.7094e-02, 6.3403e-02, -3.5733e-02, 1.2191e-02, -2.4608e-03, 2.5855e-04, -7.9716e-06, -4.4789e-07),
    7: (-21.749, -5.0538e-03, -6.6858e-04, 3.8613e-05, -2.4283e-06, -2.9831e-06, -3.3818e-07, 1.3238e-07, 4.9043e-08, -1.63e-09),
    8: (-17.298, -2.4248e-03, -1.8632e-04, -1.0391e-04, 4.6162e-07, 4.6409e-06, 1.1503e-06, 1.4679e-07, -5.9813e-09, -8.6639e-09),
    9: (7.763, -8.9942e-03, -1.1525e-03, 2.018e-03, -1.2206e-03, 4.834e-04, -1.326e-04, 2.4763e-05, -2.7428e-06, 1.3815e-07),
    10: (5.1558, -3.2569e-03, -2.7493e-03, 3.4479e-03, -1.7126e-03, 4.5545e-04, -5.8699e-05, 5.1865e-07, 7.333e-07, -6.2416e-08),
    11: (7.5002, 1.8293e-03, -2.8336e-03, 2.0999e-03, -8.5619e-04, 1.3548e-04, 1.3681e-05, -8.9017e-06, 1.31e-06, -6.9217e-08),
    12: (771.28, 9.7457e-03, -1.6671e-02, 5.606e-03, -1.8601e-05, -7.3945e-04, 2.98e-04, -5.7831e-05, 5.7935e-06, -2.3857e-07),
    13: (344.85, 1.9581e-02, -2.1688e-02, 7.7904e-03, -1.3157e-03, -8.337e-05, 8.6544e-05, -1.7486e-05, 1.6191e-06, -5.8219e-08),
    14: (-453.99, 8.0799e-03, -3.8794e-03, 7.4612e-04, -1.156e-04, 1.7028e-05, -3.4243e-06, 5.0487e-07, -3.8468e-08, 1.1698e-09),
    15: (-51.491, -1.2457e-02, 4.9744e-03, -1.9184e-03, 4.8684e-04, -8.2686e-05, 9.0322e-06, -6.0439e-07, 2.2465e-08, -3.509e-10),
    16: (-13.531, -2.5654e-03, 1.2435e-04, -1.464e-04, 2.3633e-05, -2.6642e-06, 2.0098e-07, -7.8603e-09, 9.5507e-11, 1.4937e-12),
    17: (-436.51, -3.535e-04, -3.6302e-05, -4.6291e-05, 4.654e-06, -7.4931e-08, -9.1992e-09, 4.9721e-10, -8.9218e-12, 5.1282e-14),
    18: (-0.59604, -1.0847e-02, 1.3869e-03, -9.8268e-05, 9.3602e-06, -7.5762e-07, 3.6771e-08, -1.0113e-09, 1.4847e-11, -9.2428e-14),
    19: (2.5407, -7.2293e-03, 2.6338e-04, 1.1783e-05, -2.1388e-06, 1.2869e-07, -4.4652e-09, 9.2643e-11, -1.0447e-12, 4.7754e-15),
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

"""US12782697B2/example-2: camera lens, 29 elements, 7.28 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 7.28 / 1.76
HALF_FIELD = 37.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2008.773, 4.5, (1.83481, 42.7)),  # 1
    (341.259, 1.2, None),
    (341.062, 26.91, (1.43387, 95.1)),
    (-787.949, 0.2, None),
    (568.238, 13.95, (1.43387, 95.1)),  # 5
    (-1879.821, 23.54, None),
    (357.752, 18.03, (1.43387, 95.1)),
    (-4445.688, 0.25, None),
    (290.525, 17.82, (1.43387, 95.1)),
    (2955.755, 1.58, None),  # 10
    (188.856, 15.76, (1.43387, 95.1)),
    (427.955, 3.46, None),
    (-345.896, 2.2, (2.0033, 28.3)),
    (31.848, 12.06, None),
    (-43.914, 1.45, (1.8061, 40.9)),  # 15
    (46.106, 13.42, (1.89286, 20.4)),
    (-47.62, 2.23, None),
    (-37.052, 2.0, (1.83481, 42.7)),
    (-85.494, 293.09, None),
    (105.357, 8.87, (1.788, 47.4)),  # 20
    (966.564, 4.61, None),
    (138.237, 15.88, (1.43875, 94.7)),
    (-140.363, 0.89, None),
    (144.281, 2.5, (1.85478, 24.8)),
    (71.374, 7.58, None),  # 25
    (85.602, 14.58, (1.497, 81.5)),
    (-246.445, 2.6, (1.84666, 23.8)),
    (3835.484, 0.2, None),
    (286.488, 7.43, (1.59522, 67.7)),
    (-202.605, 2.95, None),  # 30
    (0.0, 3.1, None),  # 31: stop
    (-1375.104, 1.4, (1.8919, 37.1)),
    (36.733, 0.99, None),
    (32.443, 3.92, (1.92286, 18.9)),
    (67.852, 5.93, None),  # 35
    (-42.988, 1.5, (1.883, 40.8)),
    (-62.875, 8.27, None),
    (-167.3, 1.5, (1.8919, 37.1)),
    (48.179, 4.12, (1.84666, 23.8)),
    (882.332, 5.91, None),  # 40
    (-58.557, 1.5, (1.883, 40.8)),
    (165.174, 7.84, (1.51742, 52.4)),
    (-29.157, 14.67, None),
    (63.616, 5.25, (1.53172, 48.8)),
    (-110.254, 1.73, None),  # 45
    (-74.177, 1.5, (1.8919, 37.1)),
    (36.495, 7.08, (1.48749, 70.2)),
    (-116.419, 0.2, None),
    (88.421, 7.46, (1.51633, 64.1)),
    (-36.485, 1.5, (1.883, 40.8)),  # 50
    (-83.5, 0.2, None),
    (68.076, 6.14, (1.54814, 45.8)),
    (-61.762, 10.0, None),
    (0.0, 33.0, (1.60859, 46.4)),
    (0.0, 13.2, (1.51633, 64.2)),  # 55
    (0.0, 13.24, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (0.498214, -3.31149e-07, 2.95583e-06, -4.00773e-08, 2.21467e-08, -5.61469e-09, 7.33531e-10, -5.4929e-11, 2.12417e-12, -6.92998e-15, -3.52475e-15, 1.87175e-16, -4.89522e-18, 6.71986e-20, -3.64394e-22),
    21: (-1.48686, -4.57837e-08, 3.86319e-07, -3.0348e-09, 1.46291e-10, -3.8783e-13, -4.10001e-13, 2.63636e-14, -8.6899e-16, 1.954e-17, -3.41381e-19, 4.85408e-21, -7.40021e-23, 1.21659e-24, -9.93137e-27),
    29: (1.82313, -4.15136e-07, 4.29654e-08, -8.49989e-08, 1.26702e-08, -1.10137e-09, 5.47075e-11, -1.30109e-12, -3.18988e-15, 7.55397e-16, 4.61305e-18, -1.13098e-18, 3.18382e-20, -3.86386e-22, 1.80206e-24),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12800891B2/table-19: camera lens, 21 elements, 72.045 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 72.045 / 2.91
HALF_FIELD = 16.4017

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (171.965, 1.5, (1.8061, 33.27)),  # 1
    (93.1291, 6.8201, (1.497, 81.61)),
    (-1483.955, 0.2, None),
    (80.4637, 6.8272, (1.437, 95.1)),
    (622.0322, 1.0, None),  # 5
    (45.2633, 4.9255, (1.72047, 34.71)),
    (-2246.0592, 0.2, None),
    (218.4195, 1.2, (1.755, 52.32)),
    (25.8982, 4.5749, None),
    (423.8887, 1.0, (1.6516, 58.54)),  # 10
    (61.1858, 0.8585, None),
    (35.3924, 2.9693, (1.92119, 23.96)),
    (64.2551, 4.357, None),
    (-43.3331, 1.1, (1.90043, 37.37)),
    (-443.4062, 27.0392, None),  # 15
    (0.0, 1.0, None),  # 16: stop
    (49.323, 4.8151, (1.72916, 54.67)),
    (-156.5041, 0.2, None),
    (35.8156, 1.0, (1.85451, 25.15)),
    (21.2043, 4.942, (1.59282, 68.62)),  # 20
    (51.5391, 4.6542, None),
    (-124.363, 0.9, (1.65412, 39.68)),
    (26.9786, 3.0622, (1.92119, 23.96)),
    (47.4703, 1.5, None),
    (46.6724, 7.1903, (1.59282, 68.62)),  # 25
    (-24.0601, 1.1, (1.91082, 35.25)),
    (274.6914, 2.5464, None),
    (55.2152, 5.8899, (1.85108, 40.12)),
    (-46.4995, 4.238, None),
    (142.49, 1.9607, (1.92286, 20.88)),  # 30
    (-2722.4094, 0.8, (1.755, 52.32)),
    (29.9088, 15.816, None),
    (1000.0, 4.2, (1.58313, 59.38)),
    (-95.7047, 3.1299, None),
    (833.2418, 5.0, (1.58144, 40.75)),  # 35
    (-53.6976, 8.162, None),
    (-20.3984, 1.8, (1.85108, 40.12)),
    (-47.8222, 20.0217, None),
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 40
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, -7.55407e-06, 3.96744e-10, -1.82657e-11, 4.77371e-14),
    29: (0.0, 1.09067e-06, -5.5285e-09, -1.25618e-11, 3.791e-14),
    33: (0.0, 1.76477e-05, -1.32309e-08, 1.09732e-10, -3.97701e-13),
    34: (0.0, 1.57694e-05, -9.35953e-09, 1.23267e-10, -5.07279e-13),
    37: (0.0, 4.54689e-05, -5.99527e-08, 1.64503e-10, -1.85355e-13),
    38: (0.0, 2.75334e-05, -6.79104e-08, 1.3059e-10, -1.61915e-13),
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

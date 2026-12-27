"""US12800891B2/table-13: camera lens, 22 elements, 72.042 mm, f/2.91. RayOptics 0.9.12.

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
EPD = 72.042 / 2.91
HALF_FIELD = 16.4071

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (156.799, 1.5, (1.8061, 33.27)),  # 1
    (82.1936, 8.5, (1.437, 95.1)),
    (-386.1731, 0.2, None),
    (65.5052, 7.3925, (1.497, 81.61)),
    (325.2379, 1.0, None),  # 5
    (118.805, 3.3068, (1.8061, 33.27)),
    (-238.8145, 0.2, None),
    (4543.2994, 1.1, (1.7725, 49.6)),
    (32.8014, 5.5832, None),
    (-75.1944, 1.0, (1.618, 63.39)),  # 10
    (167.3735, 0.2, None),
    (58.7908, 3.8917, (1.84666, 23.78)),
    (-359.8571, 7.1477, None),
    (-38.3817, 0.9, (1.8707, 40.73)),
    (-276.3938, 19.8051, None),  # 15
    (0.0, 1.0, None),  # 16: stop
    (73.677, 3.6741, (1.77377, 47.17)),
    (-265.4944, 0.2, None),
    (113.7271, 4.1828, (1.72916, 54.67)),
    (-89.9583, 0.2, None),  # 20
    (63.4557, 4.6037, (1.497, 81.61)),
    (-96.5853, 1.0, (1.92119, 23.96)),
    (92.4759, 2.7, None),
    (-452.444, 0.9, (1.73037, 32.23)),
    (24.372, 4.8384, (1.80518, 25.46)),  # 25
    (72.9872, 12.9935, None),
    (198.0883, 3.2572, (1.91082, 35.25)),
    (-72.2124, 0.2, None),
    (59.0048, 5.1309, (1.59282, 68.62)),
    (-41.111, 1.0, (1.90366, 31.31)),  # 30
    (2451.2836, 8.6903, None),
    (98.9713, 2.4397, (1.92286, 20.88)),
    (-368.085, 0.8, (1.91082, 35.25)),
    (33.6233, 11.3837, None),
    (47.9002, 6.8564, (1.62004, 36.3)),  # 35
    (-55.7782, 0.5432, None),
    (5000.0, 1.6, (1.51633, 64.06)),
    (44.7227, 8.1603, None),
    (-22.9749, 1.3, (1.8707, 40.73)),
    (-38.7218, 19.1188, None),  # 40
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 2.05238e-06, 2.45175e-11, 1.35807e-13, -7.1421e-17),
    37: (0.0, 3.38115e-06, 2.09052e-09, 4.56355e-11, 3.4779e-14),
    38: (0.0, 1.42791e-07, 2.50957e-09, -7.80453e-13, 1.96116e-13),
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

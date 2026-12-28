"""US9261682B2/example-3: camera lens, 15 elements, 40.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 40.8 / 2.88
HALF_FIELD = 14.835

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.3067, 6.287, (1.48749, 70.23)),  # 1
    (0.0, 0.15, None),
    (58.3004, 2.357, (1.80518, 25.42)),
    (41.5439, 1.972, None),
    (42.9221, 7.667, (1.497, 81.54)),  # 5
    (300.3014, 1.07, None),
    (133.8679, 5.45, (1.91082, 35.25)),
    (-52.817, 1.6, (1.697, 48.52)),
    (23.0332, 2.938, (1.92286, 18.9)),
    (29.6919, 6.656, None),  # 10
    (-36.1478, 1.5, (1.83481, 42.71)),
    (139.4883, 39.214, None),
    (0.0, 1.25, None),  # 13: stop
    (25.3033, 3.844, (1.7725, 49.6)),
    (62.4416, 3.67, None),  # 15
    (22.6985, 5.048, (1.43875, 94.93)),
    (-176.8538, 0.15, None),
    (318.8681, 1.4, (1.90366, 31.32)),
    (23.7626, 1.958, None),
    (21.4425, 3.394, (1.497, 81.54)),  # 20
    (54.1793, 0.15, None),
    (17.0527, 4.14, (1.58313, 59.38)),
    (-1542.0344, 2.0, None),
    (-135.3978, 1.2, (1.7432, 49.29)),
    (15.9244, 5.476, None),  # 25
    (206.7566, 1.2, (1.58313, 59.38)),
    (34.7332, 4.028, None),
    (44.185, 4.638, (1.8061, 40.88)),
    (-51.0153, 28.038, None),
    (0.0, 4.0, (1.51633, 64.14)),  # 30
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.1748, -1.5676e-05, 8.9e-08, -6.2366e-10, 8.8579e-12),
    23: (0.0, 5.1798e-05, 9.5847e-08, 2.9579e-10, 5.294e-12),
    24: (0.0, -1.0232e-05, 2.218e-07, -2.2239e-09, 9.2648e-12),
    25: (-1.1692, 7.5244e-06, 3.2729e-07, -5.0891e-09, 3.2451e-11),
    26: (0.0, 2.1885e-05, -6.5454e-08, 0.0, 0.0),
    27: (2.2748, 8.221e-06, -8.2973e-08, 0.0, 0.0),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

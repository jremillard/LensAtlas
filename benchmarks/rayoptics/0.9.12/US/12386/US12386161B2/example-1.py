"""US12386161B2/example-1: camera lens, 14 elements, 84 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 84 / 1.44
HALF_FIELD = 14.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (77.785, 4.68, (1.76385, 48.5)),  # 1
    (172.845, 0.2, None),
    (63.371, 5.95, (1.497, 81.5)),
    (170.333, 0.2, None),
    (54.7, 13.38, (1.497, 81.5)),  # 5
    (-89.309, 1.6, (1.834, 37.2)),
    (115.572, 4.26, None),
    (686.201, 3.52, (1.94594, 18)),
    (-143.362, 0.2, None),
    (457.173, 1.4, (1.673, 38.3)),  # 10
    (36.221, 13.31, None),
    (0.0, 4.29, None),  # 12: stop
    (-68.576, 1.4, (1.72825, 28.5)),
    (34.701, 9.22, (1.8707, 40.7)),
    (-101.27, 5.79, None),  # 15
    (40.392, 4.86, (1.72916, 54.7)),
    (192.612, 1.4, (1.6727, 32.1)),
    (76.112, 2.5, None),
    (206.498, 5.26, (1.85135, 40.1)),
    (-91.873, 1.0, None),  # 20
    (75.769, 4.06, (1.92286, 20.9)),
    (-274.316, 1.2, (1.77047, 29.7)),
    (29.541, 8.48, None),
    (-73.133, 3.03, (1.58313, 59.4)),
    (-253.666, 16.31, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -9.07618e-06, -6.11165e-09, -1.04661e-11),
    20: (0.0, -5.22186e-06, -4.28155e-09, -8.68689e-12),
    24: (0.0, -2.2598e-05, 2.4383e-08, -3.1325e-11),
    25: (0.0, -2.22797e-05, 2.16423e-08, -1.32136e-11),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

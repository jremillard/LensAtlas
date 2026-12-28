"""US12386162B2/example-20: camera lens, 13 elements, 36.41 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 36.41 / 1.45
HALF_FIELD = 30.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (117.5254, 2.0, (1.71736, 29.6)),  # 1
    (26.9952, 8.652, None),
    (42.97983, 2.5, (1.48749, 70.3)),
    (34.72137, 5.0, (1.94595, 18)),
    (45.1749, 9.389, None),  # 5
    (-52.71945, 6.0, (1.603, 65.4)),
    (-131.66451, 0.2, None),
    (55.12835, 9.0, (1.7725, 49.6)),
    (-66.63993, 0.2, None),
    (57.67591, 13.0, (1.59319, 67.9)),  # 10
    (-28.99052, 1.5, (1.6727, 32.2)),
    (230.60272, 5.399, None),
    (0.0, 13.354, None),  # 13: stop
    (-30.96994, 1.0, (1.6727, 32.2)),
    (1151.9058, 2.0, None),  # 15
    (-406.76312, 4.0, (1.77377, 47.2)),
    (-45.06075, 0.881, None),
    (140.10078, 6.0, (1.59319, 67.9)),
    (-58.07296, 0.5, None),
    (-100.0, 7.0, (1.59319, 67.9)),  # 20
    (-30.10496, 0.5, None),
    (74.17179, 3.0, (1.94595, 18)),
    (67.04188, 7.824, None),
    (-26.97932, 1.5, (1.64769, 33.7)),
    (-290.34268, 7.0, None),  # 25
    (0.0, 1.6, (1.5168, 63.9)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -6.93107e-07, -4.54051e-10, 1.72053e-12, -1.39325e-15),
    16: (0.0, -1.46752e-05, -1.19814e-08, 3.20679e-11, -2.43972e-13),
    24: (0.0, 1.09875e-05, 2.56103e-09, -8.6467e-12, -3.14024e-14),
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
# From surface 25, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[24:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

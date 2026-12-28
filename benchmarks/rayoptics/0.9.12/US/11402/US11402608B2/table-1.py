"""US11402608B2/table-1: camera lens, 11 elements, 83.33 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 83.33 / 1.46
HALF_FIELD = 14.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-147.744, 3.0, (1.6134, 44.3)),  # 1
    (111.331, 1.5, None),
    (117.598, 7.46, (1.43875, 95)),
    (1219.409, 2.0, None),
    (210.888, 6.26, (1.8919, 37.1)),  # 5
    (1594.059, 0.5, None),
    (96.924, 10.45, (1.43875, 95)),
    (-302.032, 26.68, None),
    (50.644, 7.51, (1.8707, 40.7)),
    (107.717, 0.3, None),  # 10
    (34.996, 10.97, (1.43875, 95)),
    (221.948, 1.3, None),
    (259.438, 3.06, (1.673, 38.3)),
    (22.654, 8.88, None),
    (0.0, 5.12, None),  # 15: stop
    (-38.068, 1.3, (1.64769, 33.8)),
    (29.772, 12.73, (1.8707, 40.7)),
    (-50.288, 2.0, (1.5927, 35.3)),
    (-131.642, 0.26, None),
    (281.928, 3.86, (1.7645, 49.1)),  # 20
    (-91.708, 37.97, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 0.497371, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, -1.227e-06, -4.331e-09, -9.893e-13, 9.429e-15, -9.391e-18),
    21: (0.0, 1.03e-06, -4.435e-09, 3.861e-12, 5.68e-15, 0.0),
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

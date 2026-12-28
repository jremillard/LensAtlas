"""US10838201B2/data-2: camera lens, 15 elements, 51.1 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 51.1 / 1.25
HALF_FIELD = 22.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.11, 9.67, (1.804, 46.58)),  # 1
    (-68.243, 1.64, (1.68893, 31.07)),
    (52.862, 0.2, None),
    (42.184, 7.47, (2.001, 29.13)),
    (2510.576, 0.7, None),  # 5
    (99.979, 1.6, (1.65412, 39.68)),
    (24.508, 7.45, None),
    (-101.919, 1.34, (1.66565, 35.64)),
    (34.799, 5.56, (1.95375, 32.32)),
    (516.053, 2.44, None),  # 10
    (0.0, 2.58, None),  # 11: stop
    (-1398.232, 10.02, (1.497, 81.54)),
    (-20.985, 1.29, (1.738, 32.26)),
    (251.143, 0.44, None),
    (87.566, 7.29, (1.76385, 48.51)),  # 15
    (-43.447, 1.28, (1.66565, 35.64)),
    (105.692, 1.79, None),
    (161.695, 7.96, (1.883, 40.8)),
    (-42.423, 1.95, None),
    (54.474, 8.77, (1.883, 40.8)),  # 20
    (-60.531, 1.54, (1.59551, 39.24)),
    (40.56, 7.14, None),
    (-58.17, 1.21, (1.673, 38.15)),
    (105.985, 5.08, (1.804, 46.58)),
    (-216.191, 14.6, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.44652e-06, -1.02693e-09, 1.91678e-12, -3.07794e-15, 2.00476e-18),
    18: (0.0, -2.17027e-06, 4.00496e-09, -1.90948e-11, 4.86536e-14, -4.89586e-17),
    25: (0.0, 3.50064e-06, -5.9867e-10, 1.34319e-11, -2.56798e-14, 2.5993e-17),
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

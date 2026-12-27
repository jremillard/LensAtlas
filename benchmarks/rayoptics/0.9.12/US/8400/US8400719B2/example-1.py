"""US8400719B2/example-1: camera lens, 9 elements, 17.487 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 17.487 / 1.75
HALF_FIELD = 32.3373

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.6162, 2.8362, (1.89292, 35.6)),  # 1
    (49.6952, 0.2, None),
    (31.0175, 1.0, (1.51788, 70.1)),
    (11.9874, 11.1817, None),
    (0.0, 4.07, None),  # 5: stop
    (-9.3974, 0.7, (1.7425, 27.2)),
    (26.3466, 0.01, (1.56732, 42.8)),
    (26.3466, 3.9978, (1.883, 40.8)),
    (-14.5614, 0.2, None),
    (18.4459, 5.1648, (1.883, 40.8)),  # 10
    (-23.9699, 0.01, (1.56732, 42.8)),
    (-23.9699, 0.7, (1.64642, 33)),
    (15.6995, 1.1904, None),
    (25.1946, 2.513, (1.68863, 52.9)),
    (-63.4953, 16.22238, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 7.34318e-06, 5.8704e-08, 0.0),
    15: (-1.0, 8.97198e-05, 1.9408e-08, 4.82039e-09),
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

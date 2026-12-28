"""US8400719B2/example-10: camera lens, 9 elements, 14.42 mm, f/1.76. RayOptics 0.9.12.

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
EPD = 14.42 / 1.76
HALF_FIELD = 37.5518

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.5782, 3.2887, (1.87384, 27)),  # 1
    (71.8987, 0.2, None),
    (55.9274, 1.0, (1.51788, 70.1)),
    (15.4795, 17.1461, None),
    (0.0, 4.07, None),  # 5: stop
    (-8.1708, 0.7, (1.74472, 27.1)),
    (24.9435, 0.01, (1.56732, 42.8)),
    (24.9435, 3.4466, (1.883, 40.8)),
    (-13.3338, 0.2, None),
    (17.9421, 3.9772, (1.883, 40.8)),  # 10
    (-23.8031, 0.01, (1.56732, 42.8)),
    (-23.8031, 0.7, (1.6319, 34.2)),
    (15.6242, 1.4078, None),
    (23.3948, 2.6189, (1.68863, 52.9)),
    (-43.8145, 16.22604, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-1.0, 1.1057e-04, -6.27408e-08, 5.37876e-09),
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

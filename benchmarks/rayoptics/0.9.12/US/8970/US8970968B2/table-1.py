"""US8970968B2/table-1: camera lens, 8 elements, 8.5 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 8.5 / 1.9
HALF_FIELD = 30.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1072.616, 0.8, (1.5168, 64.2)),  # 1
    (5.896, 2.461, None),
    (-19.039, 0.8, (1.59551, 39.2)),
    (7.534, 3.646, (1.883, 40.8)),
    (-20.795, 0.1, None),  # 5
    (9.939, 2.278, (1.7725, 49.6)),
    (-19.654, 0.8, (1.58144, 40.9)),
    (16.145, 2.572, None),
    (0.0, 2.205, None),  # 9: stop
    (-6.986, 1.0, (1.76182, 26.6)),  # 10
    (7.766, 2.792, (1.75501, 51.2)),
    (-11.214, 1.232, None),
    (14.507, 2.818, (1.8061, 40.7)),
    (-21.008, 4.194, None),
    (0.0, 0.55, (1.5168, 64.2)),  # 15
    (0.0, 2.02, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.529877, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.422e-05, 9.393e-06, 1.579e-08),
    13: (0.0, -2.804e-04, 1.077e-06, 5.386e-08),
    14: (0.0, -1.145e-04, -3.647e-06, 1.262e-07),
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

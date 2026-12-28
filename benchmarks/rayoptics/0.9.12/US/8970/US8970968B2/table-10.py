"""US8970968B2/table-10: camera lens, 8 elements, 8.5 mm, f/1.9. RayOptics 0.9.12.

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
HALF_FIELD = 30.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-185.626, 0.8, (1.8042, 46.5)),  # 1
    (7.056, 1.87, None),
    (-23.96, 0.8, (1.59551, 39.2)),
    (7.808, 3.422, (1.883, 40.8)),
    (-15.577, 0.1, None),  # 5
    (8.846, 2.653, (1.7725, 49.6)),
    (-48.559, 0.8, (1.58144, 40.9)),
    (12.233, 2.145, None),
    (0.0, 2.435, None),  # 9: stop
    (-6.621, 1.0, (1.76182, 26.6)),  # 10
    (11.577, 2.3, (1.75501, 51.2)),
    (-9.976, 1.232, None),
    (15.612, 2.322, (1.72903, 54)),
    (-16.856, 6.335, None),
    (0.0, 0.55, (1.5168, 64.2)),  # 15
    (0.0, 0.62, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.530312, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.306e-05, 1.225e-05, -2.065e-08),
    13: (0.0, -3.359e-04, 2.201e-06, 5.267e-08),
    14: (0.0, -1.177e-04, -4.555e-06, 1.583e-07),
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

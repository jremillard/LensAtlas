"""US8363333B2/table-15: camera lens, 13 elements, 59.56 mm, f/2.9. RayOptics 0.9.12.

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
EPD = 59.56 / 2.9
HALF_FIELD = 19.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.206, 1.9, (1.83481, 42.7)),  # 1
    (22.239, 0.2, (1.52972, 42.7)),
    (22.667, 5.515, None),
    (77.666, 4.295, (1.72916, 54.7)),
    (-89.706, 0.5, None),  # 5
    (38.075, 3.27, (1.60311, 60.7)),
    (94.651, 2.74, None),
    (1039.216, 1.2, (1.58913, 61.2)),
    (25.436, 5.15, None),
    (-29.797, 1.7, (1.70154, 41.2)),  # 10
    (25.978, 8.59, (1.83481, 42.7)),
    (-30.192, 11.62, None),
    (0.0, 17.965, None),  # 13: stop
    (119.639, 3.433, (1.497, 81.6)),
    (-42.524, 0.1, None),  # 15
    (40.6, 4.626, (1.58913, 61.2)),
    (-40.743, 2.491, (1.84666, 23.8)),
    (-385.713, 1.7, None),
    (213.039, 1.3, (1.72342, 38)),
    (25.057, 2.576, None),  # 20
    (2489.843, 1.3, (1.60311, 60.7)),
    (41.33, 0.844, None),
    (35.297, 3.587, (1.80518, 25.5)),
    (259.291, 39.712997, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.098e-07, 1.105e-08, -5.748e-11, 1.008e-13, 5.344e-17),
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

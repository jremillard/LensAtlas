"""US9001440B2/table-25: camera lens, 10 elements, 36 mm, f/2.9. RayOptics 0.9.12.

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
EPD = 36 / 2.9
HALF_FIELD = 22.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-176.109, 1.2, (1.8045, 39.6)),  # 1
    (20.265, 8.9, None),
    (31.798, 3.99, (1.90366, 31.3)),
    (-59.353, 3.2, None),
    (135.253, 5.2, (1.59282, 68.6)),  # 5
    (-14.92, 1.2, (1.56732, 42.8)),
    (685.069, 4.9, None),
    (-18.113, 1.2, (1.68893, 31.2)),
    (35.948, 6.13, (1.497, 81.6)),
    (-27.799, 0.2, None),  # 10
    (-181.208, 3.3, (1.72903, 54)),
    (-27.013, 1.0, None),
    (0.0, 2.0, None),  # 13: stop
    (89.593, 1.2, (1.58913, 61.2)),
    (45.865, 6.1, None),  # 15
    (760.641, 2.4, (1.834, 37.3)),
    (-58.786, 0.68, None),
    (-40.508, 1.2, (1.80518, 25.5)),
    (-61.913, 35.998253, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, 6.685e-06, 1.953e-08),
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

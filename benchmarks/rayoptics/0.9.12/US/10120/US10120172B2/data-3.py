"""US10120172B2/data-3: camera lens, 10 elements, 48 mm, f/3.6. RayOptics 0.9.12.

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
EPD = 48 / 3.6
HALF_FIELD = 15.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.25, 2.6, (1.85478, 24.8)),  # 1
    (50.631, 0.2, None),
    (43.293, 0.8, (1.53775, 74.7)),
    (11.424, 8.1, None),
    (-186.996, 2.34, (1.7725, 49.6)),  # 5
    (-38.655, 5.77, None),
    (-14.98, 0.8, (1.78472, 25.7)),
    (554.539, 4.68, (1.6968, 55.5)),
    (-19.196, 0.15, None),
    (55.068, 5.0, (1.58313, 59.4)),  # 10
    (-18.319, 0.5, None),
    (0.0, 1.84, None),  # 12: stop
    (-161.193, 1.63, (1.95906, 17.5)),
    (-49.264, 0.6, (1.6134, 44.3)),
    (19.274, 12.0, None),  # 15
    (0.0, 17.48, None),
    (-123.248, 5.08, (1.62299, 58.2)),
    (-23.813, 1.3, (1.85478, 24.8)),
    (-29.552, 38.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -9.9772e-06, 4.05621e-09, 0.0, 0.0),
    11: (0.0, 1.86618e-05, 1.60228e-08, 3.81452e-11, 1.61469e-13),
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

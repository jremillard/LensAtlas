"""US11714260B2/example-1: camera lens, 10 elements, 28.6 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 28.6 / 1.85
HALF_FIELD = 37.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (166.725, 1.5, (1.51633, 64.1)),  # 1
    (17.847, 13.73, None),
    (30.903, 3.94, (1.90043, 37.4)),
    (-170.378, 3.36, None),
    (-200.954, 4.0, (1.91082, 35.3)),  # 5
    (-21.588, 1.0, (1.72825, 28.5)),
    (90.491, 2.02, None),
    (0.0, 3.27, None),  # 8: stop
    (70.847, 1.74, (1.804, 46.5)),
    (-300.114, 3.64, None),  # 10
    (-18.714, 1.0, (1.85478, 24.8)),
    (38.885, 5.54, (1.497, 81.5)),
    (-28.697, 0.15, None),
    (248.946, 4.85, (1.95375, 32.3)),
    (-29.607, 4.37, None),  # 15
    (-66.159, 2.2, (1.72916, 54.7)),
    (-40.851, 10.0, None),
    (-23.83, 1.5, (1.51742, 52.4)),
    (-45.53, 13.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, 1.51499e-05, -1.89505e-08, 4.59451e-10, -1.29807e-12, -2.87757e-15),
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

"""US11256071B2/example-4: camera lens, 15 elements, 51.5 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 51.5 / 1.24
HALF_FIELD = 22.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.892, 12.42, (1.76802, 49.2)),  # 1
    (-55.277, 1.0, (1.738, 32.3)),
    (76.505, 2.38, None),
    (41.265, 5.51, (1.95375, 32.3)),
    (419.045, 0.67, None),  # 5
    (85.376, 1.0, (1.65412, 39.7)),
    (23.769, 6.53, None),
    (-86440.894, 1.0, (1.66565, 35.6)),
    (30.477, 9.98, (2.001, 29.1)),
    (97.639, 3.47, None),  # 10
    (0.0, 3.09, None),  # 11: stop
    (810.446, 9.76, (1.43875, 94.7)),
    (-23.577, 1.67, (1.72047, 34.7)),
    (246.328, 0.35, None),
    (57.202, 10.09, (1.76385, 48.5)),  # 15
    (-30.594, 0.99, (1.66565, 35.6)),
    (56.589, 1.73, None),
    (71.756, 6.81, (1.854, 40.4)),
    (-47.378, 0.06, None),
    (53.489, 9.22, (1.883, 40.8)),  # 20
    (-44.512, 1.98, (1.66565, 35.6)),
    (34.871, 9.28, None),
    (-40.641, 1.96, (1.6134, 44.3)),
    (-2480.291, 2.96, (1.854, 40.4)),
    (-154.75, 9.96, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.25274e-06, -4.1495e-10, 9.58468e-14, 2.22678e-17, 0.0),
    18: (0.0, -2.25923e-06, 8.73754e-10, -3.92386e-12, -8.48899e-18, 0.0),
    19: (0.0, 1.43503e-06, 8.01071e-10, -1.43275e-12, 0.0, 0.0),
    25: (0.0, 2.90301e-06, 2.73324e-10, 1.09277e-11, -1.31337e-14, 5.68359e-18),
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

"""US12535661B2/example-3: camera lens, 8 elements, 32.769 mm, f/1.3. RayOptics 0.9.12.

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
EPD = 32.769 / 1.3
HALF_FIELD = 33.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-34.982, 1.72, (1.56732, 42.8)),  # 1
    (-1471.329, 0.26, None),
    (32.035, 4.31, (2.001, 29.1)),
    (62.05, 4.23, None),
    (0.0, -1.32, None),  # 5: stop
    (39.41, 6.35, (1.76802, 49.2)),
    (-62.914, 0.26, None),
    (240.996, 9.76, (1.83481, 42.7)),
    (-24.711, 1.22, (1.95906, 17.5)),
    (70.238, 2.27, None),  # 10
    (-134.854, 1.3, (1.51742, 52.4)),
    (30.947, 10.29, (2.001, 29.1)),
    (-79.769, 8.91, None),
    (-52.288, 3.17, (1.5311, 55.9)),
    (39.677, 2.33, None),  # 15
    (0.0, 1.32, (1.51633, 64.1)),
    (0.0, 1.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -6.13545e-06, -1.44574e-09, -1.47924e-11, 0.0, 0.0),
    7: (0.0, 8.86317e-06, -8.16501e-09, -3.29535e-12, 0.0, 0.0),
    14: (0.0, -2.05387e-04, 6.74266e-07, -8.45397e-10, -3.06569e-12, 9.44273e-15),
    15: (0.0, -1.54301e-04, 6.03056e-07, -1.54705e-09, 2.25864e-12, -1.37472e-15),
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

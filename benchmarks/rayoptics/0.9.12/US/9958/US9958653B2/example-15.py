"""US9958653B2/example-15: camera lens, 13 elements, 14.43 mm, f/1.29. RayOptics 0.9.12.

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
EPD = 14.43 / 1.29
HALF_FIELD = 41.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.248, 1.5, (1.48749, 70.23)),  # 1
    (17.0, 4.0, None),
    (24.002, 1.5, (1.497, 81.61)),
    (14.349, 4.51, None),
    (65.084, 1.5, (1.437, 95)),  # 5
    (22.522, 0.81, None),
    (25.834, 5.03, (2.001, 29.14)),
    (-61.404, 1.0, (1.51633, 64.14)),
    (15.19, 7.21, None),
    (-20.209, 1.2, (1.84666, 23.78)),  # 10
    (21.02, 5.71, (1.72916, 54.68)),
    (-33.368, 1.4, None),
    (0.0, 1.0, None),  # 13: stop
    (91.934, 5.42, (2.001, 29.14)),
    (-28.949, 0.4, None),  # 15
    (28.443, 7.32, (1.497, 81.61)),
    (-24.446, 1.2, (2.001, 29.14)),
    (-100.478, 2.1, None),
    (71.73, 1.2, (1.88202, 37.22)),
    (24.866, 8.84, None),  # 20
    (33.158, 6.93, (1.59201, 67.02)),
    (-19.644, 2.1, None),
    (-127.949, 1.5, (1.84666, 23.78)),
    (494.026, 11.46, None),
    (0.0, 2.66, (1.51633, 64.14)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.15247e-05, -2.93936e-07, 5.98745e-10),
    4: (0.0, 8.69902e-06, -3.66102e-07, -8.05586e-11),
    19: (0.0, 3.09849e-05, -7.67649e-08, 1.52039e-10),
    20: (0.0, 3.80996e-05, -5.06882e-08, 6.7934e-11),
    21: (0.0, -7.46752e-06, 2.20795e-08, -3.76506e-12),
    22: (0.0, 4.26645e-05, -4.46638e-08, 2.07315e-10),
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

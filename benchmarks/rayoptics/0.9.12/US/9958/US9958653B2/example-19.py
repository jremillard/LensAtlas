"""US9958653B2/example-19: camera lens, 13 elements, 14.43 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 14.43 / 1.28
HALF_FIELD = 41.34

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.008, 1.5, (1.48749, 70.23)),  # 1
    (17.046, 4.0, None),
    (22.438, 1.5, (1.497, 81.61)),
    (13.681, 4.48, None),
    (34.466, 4.65, (2.001, 29.14)),  # 5
    (-62.294, 1.0, (1.72916, 54.68)),
    (19.42, 6.87, None),
    (-14.34, 1.2, (1.85478, 24.8)),
    (95.953, 5.47, (1.72916, 54.68)),
    (-22.6, 0.4, None),  # 10
    (293.755, 5.06, (2.001, 29.14)),
    (-29.371, 0.4, None),
    (39.907, 7.06, (1.72916, 54.68)),
    (-24.36, 1.2, (2.001, 29.14)),
    (-106.741, 1.0, None),  # 15
    (0.0, 4.1, None),  # 16: stop
    (59.258, 1.2, (1.88202, 37.22)),
    (22.886, 8.66, None),
    (33.671, 6.24, (1.497, 81.61)),
    (-22.429, 2.1, None),  # 20
    (288.426, 1.5, (1.85478, 24.8)),
    (42.487, 3.57, (1.72916, 54.68)),
    (-112.933, 11.29, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 5.55439e-05, -3.8981e-07, 7.66562e-10),
    4: (0.0, 5.4431e-05, -4.20176e-07, -3.46582e-10),
    17: (0.0, -4.4882e-06, 1.23396e-07, -3.36602e-10),
    18: (0.0, -5.47399e-07, 1.13967e-07, -2.33908e-10),
    19: (0.0, -9.41048e-06, 1.43643e-08, -5.00206e-11),
    20: (0.0, 2.60519e-05, -2.74315e-08, 5.37828e-11),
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

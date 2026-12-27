"""US9507125B2/example-2: miniature camera lens, 7 elements, 7.47 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.47 / 2.6
HALF_FIELD = 38.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.712, 0.48, (1.543812, 55.5699)),  # 1
    (6.56, 0.28, None),
    (0.0, -0.08, None),  # 3: stop
    (8.676, 0.51, (1.5438, 55.57)),
    (-28.537, 0.029, None),  # 5
    (5.944, 0.564, (1.6349, 23.97)),
    (3.045, 0.343, None),
    (12.794, 0.681, (1.5438, 55.57)),
    (-7.984, 0.998, None),
    (-2.392, 1.186, (1.5438, 55.57)),  # 10
    (-2.386, 0.021, None),
    (7.769, 1.476, (1.5438, 55.57)),
    (5.147, 0.864, None),
    (-62.288, 1.105, (1.6142, 25.58)),
    (7.497, 0.295, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.802e-03, -6.602e-04, -1.594e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -7.443e-03, 4.272e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 4.772e-03, -8.917e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.916e-03, -1.288e-03, -1.301e-03, 4.056e-04, 0.0, 0.0, 0.0),
    6: (-29.47, -7.007e-03, -4.097e-05, 1.627e-04, 1.594e-04, 0.0, 0.0, 0.0),
    7: (-6.483, -1.314e-03, 1.491e-03, 1.157e-04, -4.045e-05, 2.816e-05, -3.481e-06, 0.0),
    8: (0.0, 5.325e-04, 8.206e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 3.947e-03, 1.154e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.56e-02, -5.492e-04, 5.607e-05, 0.0, 0.0, 0.0, 0.0),
    11: (-1.009, -4.529e-05, 1.183e-04, -1.005e-04, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.29e-02, 3.363e-04, -3.456e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.005e-02, 1.892e-04, -5.343e-06, -1.581e-07, 0.0, 0.0, 0.0),
    14: (0.0, -5.997e-03, 1.359e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -9.601e-03, 3.703e-04, -5.393e-06, -1.896e-07, 5.631e-09, 1.437e-10, -4.749e-12),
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

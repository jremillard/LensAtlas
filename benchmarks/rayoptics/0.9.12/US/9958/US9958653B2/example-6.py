"""US9958653B2/example-6: camera lens, 12 elements, 14.28 mm, f/1.41. RayOptics 0.9.12.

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
EPD = 14.28 / 1.41
HALF_FIELD = 41.755

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.0, 1.5, (1.59522, 67.74)),  # 1
    (12.478, 5.84, None),
    (40.0, 1.0, (1.497, 81.61)),
    (14.998, 3.16, None),
    (35.972, 3.92, (2.001, 29.13)),  # 5
    (-42.32, 1.0, (1.43875, 94.93)),
    (414.837, 4.27, None),
    (-27.03, 1.2, (1.80518, 25.42)),
    (18.406, 5.66, (1.497, 81.61)),
    (-30.278, 1.4, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (68.685, 4.59, (2.001, 29.13)),
    (-26.82, 0.4, None),
    (36.721, 5.71, (1.59522, 67.74)),
    (-19.927, 1.2, (1.84666, 23.78)),  # 15
    (694.79, 2.8, None),
    (75.396, 1.2, (1.72903, 54.04)),
    (17.574, 5.84, None),
    (41.636, 6.0, (1.72903, 54.04)),
    (-16.928, 0.4, None),  # 20
    (-32.103, 1.4, (1.84666, 23.78)),
    (-107.619, 11.35, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.55995e-05, -8.99603e-08, 0.0),
    4: (0.0, -5.23687e-05, -2.97602e-07, -1.85881e-10),
    17: (0.0, -4.88103e-06, -1.26125e-07, 5.63953e-10),
    18: (0.0, 1.93156e-05, -1.60732e-07, 0.0),
    19: (0.0, 1.68798e-05, 1.8607e-08, 2.04658e-11),
    20: (0.0, 5.56507e-05, -3.84768e-08, 5.5656e-10),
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

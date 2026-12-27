"""US9110231B2/embodiment-1: camera lens, 9 elements, 1 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 2.09
HALF_FIELD = 43.7315

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.4277, 0.0515, (1.525, 70.3)),  # 1
    (0.5451, 0.4915, None),
    (-1.6221, 0.0344, (1.56732, 42.8)),
    (-19.341, 0.0043, None),
    (1.0128, 0.2255, (1.8042, 46.5)),  # 5
    (-2.8865, 0.0644, None),
    (0.0, 0.1074, None),  # 7: stop
    (-1.9514, 0.043, (1.684, 31.3)),
    (0.4421, 0.3165, (1.91082, 35.2)),
    (-1.7319, 0.2062, None),  # 10
    (-0.7026, 0.0473, (2.00178, 19.3)),
    (71.0473, 0.1411, (1.8042, 46.5)),
    (-1.0967, 0.1495, None),
    (5.8979, 0.2577, (2.00069, 25.5)),
    (-1.3535, 0.1678, None),  # 15
    (-1.1587, 0.0515, (1.80518, 25.5)),
    (-3.8054, 0.471444, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.76459e-04, 3.09254e-01, -3.54627e+00, 1.26107e+01, 1.74223e+00),
    8: (0.0, -2.66915e-01, 2.45018e+00, -4.57864e+01, 3.24551e+02, -1.16477e+03),
    11: (0.0, -1.07541e+00, 6.37889e+00, -2.05439e+02, 1.8208e+03, -8.1235e+03),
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

"""US12529871B2/embodiment-2: wide-angle lens, 7 elements, 4.738 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.738 / 1.9
HALF_FIELD = 56.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.207, 1.0, (1.83, 42.7)),  # 1
    (5.349, 6.42, None),
    (-8.637, 4.66, (1.81, 40.9)),
    (-13.253, 0.08, None),
    (17.85, 2.4, (1.85, 32.3)),  # 5
    (-433.327, 0.143, None),
    (0.0, 3.195, None),  # 7: stop
    (12.848, 3.129, (1.62, 63.4)),
    (-73.063, 0.153, None),
    (10.962, 3.237, (1.59, 68.5)),  # 10
    (-15.788, 0.849, (1.92, 18.9)),
    (12.407, 0.629, None),
    (13.842, 2.4, (1.81, 40.9)),
    (-47.622, 0.691, None),
    (0.0, 1.0, (1.52, 64.2)),  # 15
    (0.0, 5.011, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-3.598, -3.095e-04, -8.092e-06, 4.427e-07, -2.853e-08, 6.936e-10),
    14: (48.999, 1.381e-04, -7.097e-06, 4.145e-07, -1.928e-08, 4.682e-10),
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

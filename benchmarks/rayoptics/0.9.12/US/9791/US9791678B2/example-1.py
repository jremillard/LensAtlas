"""US9791678B2/example-1: camera lens, 12 elements, 18.5 mm, f/4.11. RayOptics 0.9.12.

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
EPD = 18.5 / 4.11
HALF_FIELD = 39.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.9802, 2.0, (1.84666, 23.78)),  # 1
    (30.68, 4.0, (1.755, 52.29)),
    (335.7161, 1.86981, None),
    (46.5048, 1.0, (1.816, 46.63)),
    (9.6609, 3.5, None),  # 5
    (-23.7772, 1.0, (1.816, 46.63)),
    (23.5386, 0.3, None),
    (17.5556, 3.5, (1.85026, 32.35)),
    (-15.6449, 1.0, (1.755, 52.29)),
    (228.0043, 9.61764, None),  # 10
    (0.0, 0.528, None),  # 11: stop
    (15.3232, 2.0, (1.5168, 64.12)),
    (1154.3277, 0.066, None),
    (12.4462, 3.0, (1.49782, 82.56)),
    (-21.9705, 1.0, (1.85026, 32.35)),  # 15
    (39.0608, 3.59458, None),
    (-18.6716, 1.6, (1.51823, 58.89)),
    (-12.8073, 0.1, None),
    (12.4847, 2.0, (1.5168, 64.12)),
    (34.3216, 0.7, None),  # 20
    (60.0, 1.0, (1.5168, 64.12)),
    (17.7163, 27.115509, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.4197, 6.8136e-05, 2.12992e-06, -3.60026e-08, 8.02177e-10),
    21: (-194.9, -1.53238e-04, -3.21406e-06, 8.44333e-09, 2.91566e-10),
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

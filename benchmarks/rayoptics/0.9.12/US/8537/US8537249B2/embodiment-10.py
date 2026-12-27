"""US8537249B2/embodiment-10: camera lens, 14 elements, 46.351 mm, f/4.12. RayOptics 0.9.12.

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
EPD = 46.351 / 4.12
HALF_FIELD = 13.3999

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.5509, 3.9755, (1.48749, 70.4)),  # 1
    (-519.191, 0.15, None),
    (51.782, 1.0, (1.85026, 32.3)),
    (34.9599, 5.0, (1.497, 81.6)),
    (174.2956, 1.0928, None),  # 5
    (816.5766, 0.8, (1.8061, 33.3)),
    (12.3706, 2.0468, (1.94595, 18)),
    (23.6755, 1.3728, None),
    (-29.7128, 0.7, (1.8042, 46.5)),
    (963.8127, 12.7265, None),  # 10
    (17.0583, 3.8949, (1.73077, 40.5)),
    (250.1186, 1.5545, None),
    (0.0, 1.5, None),  # 13: stop
    (32.085, 0.8, (1.90366, 31.3)),
    (11.5461, 3.9564, (1.48749, 70.4)),  # 15
    (50.387, 1.6, None),
    (20.6014, 5.0, (1.58913, 61.3)),
    (-19.6206, 0.7, (1.76182, 26.6)),
    (-30.1835, 4.447, None),
    (34.7886, 0.7, (1.7725, 49.6)),  # 20
    (15.5636, 18.1701, None),
    (-19.9073, 0.8, (1.8042, 46.5)),
    (549.0279, 2.275, None),
    (48.0291, 3.6863, (1.84666, 23.8)),
    (-65.0183, 15.051278, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.49807e-05, -1.54639e-08, -2.07445e-09, -1.62546e-11),
    12: (0.0, -4.11674e-06, 1.04608e-07, -4.69379e-09, 1.31157e-12),
    17: (0.0, -3.28399e-05, 1.1361e-07, -2.10255e-09, 1.70015e-11),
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

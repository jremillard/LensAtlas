"""US9791678B2/example-3: camera lens, 13 elements, 18.5 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 18.5 / 4.1
HALF_FIELD = 39.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.1301, 2.0, (1.84666, 23.78)),  # 1
    (34.4788, 4.0, (1.755, 52.29)),
    (-1592.1864, 2.27464, None),
    (130.1252, 1.0, (1.816, 46.63)),
    (11.593, 3.0, None),  # 5
    (-40.3914, 1.0, (1.816, 46.63)),
    (17.5015, 0.5, None),
    (14.9985, 3.0, (1.85026, 32.35)),
    (-19.3436, 0.2, None),
    (-21.6269, 1.0, (1.755, 52.29)),  # 10
    (42.891, 10.81496, None),
    (0.0, 0.528, None),  # 12: stop
    (13.7052, 2.0, (1.5168, 64.12)),
    (132.6864, 0.066, None),
    (12.2707, 3.0, (1.49782, 82.56)),  # 15
    (-22.2725, 1.0, (1.85026, 32.35)),
    (35.8394, 3.26792, None),
    (-84.5308, 2.0, (1.755, 52.29)),
    (-19.7674, 1.0, (1.51823, 58.89)),
    (-45.5513, 0.1, None),  # 20
    (13.3653, 2.0, (1.5168, 64.12)),
    (28.4375, 1.0, None),
    (60.0, 1.0, (1.5168, 64.12)),
    (22.2132, 26.253242, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.3176, 7.4541e-05, 7.51234e-07, -1.55086e-08, 5.32599e-10),
    23: (-195.6, -1.37031e-04, -4.64625e-06, 5.56028e-08, -5.34034e-10),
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

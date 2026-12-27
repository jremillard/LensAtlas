"""US8717682B2/embodiment-8: camera lens, 8 elements, 14.45 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 14.45 / 2.58
HALF_FIELD = 37.3842

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.6723, 0.5, (1.6968, 55.5)),  # 1
    (7.38, 3.8497, None),
    (-60.5713, 0.5, (1.48749, 70.4)),
    (12.1857, 2.1853, (1.83481, 42.7)),
    (-40.766, 1.225, None),  # 5
    (0.0, 2.5, None),  # 6: stop
    (0.0, 0.7816, None),
    (-22.4209, 1.4083, (1.48749, 70.4)),
    (-11.9289, 1.3854, None),
    (-6.915, 0.5, (1.78472, 25.7)),  # 10
    (33.4568, 3.4451, (1.80359, 40.8)),
    (-7.5805, 2.6772, None),
    (32.943, 2.1261, (1.67791, 55.5)),
    (-55.6557, 1.4, None),
    (-52.3953, 0.7, (1.684, 31.3)),  # 15
    (572.1971, 15.215001, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 1.24e-04, 1.37e-06, -4.5e-09, 7.24e-10),
    15: (0.0, 5.03e-05, -9.57e-07, 7.44e-09, -4.21e-11),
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

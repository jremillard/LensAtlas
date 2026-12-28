"""US10866390B2/embodiment-4: camera lens, 12 elements, 85 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 85 / 1.24
HALF_FIELD = 14.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.805, 6.04, (1.6968, 55.5)),  # 1
    (150.0, 0.3, None),
    (48.997, 10.59, (1.497, 81.5)),
    (112.314, 0.3, None),
    (44.793, 14.92, (1.497, 81.5)),  # 5
    (178.34, 0.5, None),
    (78.439, 4.67, (1.72047, 34.7)),
    (27.087, 12.25, None),
    (0.0, 9.33, None),  # 9: stop
    (-64.767, 1.6, (1.66565, 35.6)),  # 10
    (90.627, 8.98, (1.83481, 42.7)),
    (-61.973, 2.16, None),
    (-34.695, 1.6, (1.5927, 35.3)),
    (103.606, 6.42, (1.90043, 37.4)),
    (-52.401, 1.93, None),  # 15
    (143.075, 13.75, (1.804, 46.5)),
    (-36.574, 2.5, (1.6727, 32.1)),
    (213.011, 7.26, None),
    (-46.532, 2.0, (1.48749, 70.2)),
    (934.103, 3.7, (1.90043, 37.4)),  # 20
    (-129.514, 13.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.32313e-06, -3.85588e-11, 1.21051e-13),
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

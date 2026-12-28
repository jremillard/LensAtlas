"""US9001440B2/table-21: camera lens, 10 elements, 92.28 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 92.28 / 2.9
HALF_FIELD = 20.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (863.309, 2.5, (1.7725, 49.6)),  # 1
    (46.45, 18.57, None),
    (56.361, 9.79, (1.83481, 42.7)),
    (-308.43, 14.33, None),
    (149.477, 13.07, (1.59282, 68.6)),  # 5
    (-33.606, 2.0, (1.58144, 40.9)),
    (633.069, 4.0, None),
    (0.0, 7.64, None),  # 8: stop
    (-32.938, 2.0, (1.68893, 31.2)),
    (181.952, 9.23, (1.497, 81.6)),  # 10
    (-44.594, 0.2, None),
    (154.466, 5.55, (1.8061, 40.7)),
    (-79.48, 4.999, None),
    (-1374.147, 2.0, (1.48749, 70.4)),
    (56.337, 9.48, None),  # 15
    (-101.426, 4.39, (1.834, 37.3)),
    (-58.472, 10.25, None),
    (-45.671, 2.0, (1.7725, 49.6)),
    (-60.467, 60.002544, None),
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, 1.135e-06, 1.385e-10),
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

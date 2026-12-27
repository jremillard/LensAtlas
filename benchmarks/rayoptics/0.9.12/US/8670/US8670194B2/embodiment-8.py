"""US8670194B2/embodiment-8: camera lens, 9 elements, 13.55 mm, f/2.58. RayOptics 0.9.12.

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
EPD = 13.55 / 2.58
HALF_FIELD = 39.154

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.0, 0.7, (1.58332, 59.1)),  # 1
    (6.811, 3.7833, None),
    (121.5537, 0.45, (1.56732, 42.8)),
    (10.3987, 0.01, (1.56732, 42.8)),
    (10.3987, 1.8165, (1.83481, 42.7)),  # 5
    (-45.3778, 0.1596, None),
    (0.0, 3.37, None),  # 7: stop
    (-21.9439, 1.382, (1.8042, 46.5)),
    (-11.9289, 2.5365, None),
    (0.0, 1.4596, None),  # 10
    (-9.3683, 0.45, (1.84666, 23.8)),
    (54.7443, 0.01, (1.56732, 42.8)),
    (54.7443, 3.2928, (1.8042, 46.5)),
    (-9.9425, 0.2, None),
    (184.2954, 1.5099, (1.80359, 40.8)),  # 15
    (-34.1785, 16.568631, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.31e-05, 5.94e-06, -3.37e-07, 8.57e-09),
    16: (0.0, 4.59e-05, 8.54e-07, -1.91e-08, 1.88e-10),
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

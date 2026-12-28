"""US10120172B2/data-1: camera lens, 10 elements, 36.1 mm, f/2.92. RayOptics 0.9.12.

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
EPD = 36.1 / 2.92
HALF_FIELD = 20.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.165, 2.48, (1.85478, 24.8)),  # 1
    (3300.513, 1.0, (1.48749, 70.2)),
    (10.582, 5.9, None),
    (0.0, 2.59, None),
    (-125.841, 2.25, (1.804, 46.6)),  # 5
    (-37.952, 4.58, None),
    (-15.269, 0.9, (1.85478, 24.8)),
    (59.19, 4.63, (1.7859, 44.2)),
    (-19.645, 0.18, None),
    (40.662, 5.98, (1.58313, 59.4)),  # 10
    (-17.849, 0.5, None),
    (0.0, 3.08, None),  # 12: stop
    (-98.208, 2.15, (1.95906, 17.5)),
    (-23.966, 0.5, (1.8061, 33.3)),
    (21.148, 5.43, None),  # 15
    (0.0, 12.37, None),
    (99.857, 7.67, (1.62299, 58.2)),
    (-19.603, 1.1, (1.6727, 32.1)),
    (-33.023, 35.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -9.11209e-06, -7.29675e-08, 6.7726e-10),
    11: (0.0, 2.71641e-05, -5.37377e-08, 7.10081e-10),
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

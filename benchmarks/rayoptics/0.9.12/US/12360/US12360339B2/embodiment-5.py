"""US12360339B2/embodiment-5: camera lens, 8 elements, 20.1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 20.1 / 2.9
HALF_FIELD = 42.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (370.091, 1.2, (1.6516, 58.5)),  # 1
    (10.962, 11.82, None),
    (23.532, 2.35, (1.816, 46.6)),
    (-261.263, 1.97, None),
    (0.0, 1.8, None),  # 5: stop
    (55.0, 6.46, (1.816, 46.6)),
    (-9.617, 0.91, (1.90366, 31.3)),
    (-22.024, 4.64, None),
    (-15.178, 0.92, (1.69895, 30.1)),
    (37.405, 3.54, (1.59282, 68.6)),  # 10
    (-45.47, 2.59, None),
    (-18.407, 2.1, (1.5311, 55.9)),
    (-15.903, 6.8, None),
    (111.462, 5.73, (1.51633, 64.1)),
    (-53.364, 11.16, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (0.0, -4.23116e-05, -3.29069e-07, 3.49757e-08, -2.97301e-10, 7.14062e-13, -9.3972e-16),
    13: (0.0, 5.00081e-05, -5.09273e-07, 3.35843e-08, -2.22271e-10, 2.0327e-13, 1.10164e-15),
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

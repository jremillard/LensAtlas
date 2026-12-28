"""US9235025B2/example-4: camera lens, 10 elements, 50.75 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 50.75 / 1.45
HALF_FIELD = 23.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.556, 5.51, (1.854, 40.4)),  # 1
    (-185.573, 1.55, None),
    (-82.615, 1.3, (1.80809, 22.8)),
    (116.619, 0.2, None),
    (95.909, 4.83, (1.883, 40.8)),  # 5
    (-85.738, 0.48, None),
    (673.485, 2.92, (1.80809, 22.8)),
    (-68.661, 1.6, (1.72916, 54.7)),
    (31.342, 11.19, None),
    (0.0, 0.7, None),  # 10: stop
    (49.193, 4.72, (1.804, 46.6)),
    (-47.373, 1.2, (1.64769, 33.8)),
    (31.079, 7.72, None),
    (-16.912, 1.5, (1.85478, 24.8)),
    (170.183, 7.47, (1.883, 40.8)),  # 15
    (-25.506, 0.15, None),
    (138.154, 6.83, (1.854, 40.4)),
    (-42.713, 38.29, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.03324e-06, -1.40953e-09, 1.77105e-12, 8.86546e-18, 0.0),
    9: (0.0, 6.61881e-07, 1.24378e-08, -1.05623e-10, 4.7196e-13, -8.97003e-16),
    18: (0.0, 1.91816e-06, 1.18504e-09, -2.06851e-12, 1.92835e-15, 0.0),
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

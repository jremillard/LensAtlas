"""US8363333B2/table-18: camera lens, 12 elements, 60.82 mm, f/2.9. RayOptics 0.9.12.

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
EPD = 60.82 / 2.9
HALF_FIELD = 19.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.576, 1.224, (1.8208, 42.7)),  # 1
    (25.532, 4.063, None),
    (80.703, 4.43, (1.72916, 54.7)),
    (-79.909, 0.218, None),
    (123.519, 2.415, (1.60311, 60.7)),  # 5
    (-2577.765, 3.204, None),
    (117.431, 1.557, (1.54814, 45.8)),
    (23.18, 5.796, None),
    (-26.154, 1.5, (1.70154, 41.2)),
    (25.041, 8.421, (1.8061, 40.7)),  # 10
    (-27.642, 12.651, None),
    (0.0, 15.813, None),  # 12: stop
    (107.579, 3.667, (1.497, 81.6)),
    (-45.015, 0.1, None),
    (43.03, 4.989, (1.60311, 60.7)),  # 15
    (-39.811, 1.647, (1.84666, 23.8)),
    (-162.408, 1.5, None),
    (95.461, 1.5, (1.7433, 49.2)),
    (20.135, 3.075, None),
    (256.417, 1.5, (1.6398, 34.6)),  # 20
    (67.162, 0.129, None),
    (27.136, 2.762, (1.80518, 25.5)),
    (47.599, 42.336382, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.813e-06, 3.006e-09, 4.575e-12, 3.57e-14),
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

"""US9958653B2/example-10: camera lens, 14 elements, 17.27 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 17.27 / 1.29
HALF_FIELD = 36.465

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.574, 1.5, (1.48749, 70.23)),  # 1
    (15.584, 8.5, None),
    (-659.095, 1.2, (1.497, 81.61)),
    (25.626, 1.71, None),
    (29.244, 6.27, (2.00069, 25.46)),  # 5
    (-34.706, 1.2, (1.58144, 40.75)),
    (23.314, 4.79, None),
    (-26.565, 1.2, (1.85478, 24.8)),
    (25.266, 6.29, (1.6968, 55.53)),
    (-35.206, 0.2, None),  # 10
    (61.09, 4.37, (1.72916, 54.68)),
    (-42.527, 0.2, None),
    (49.281, 5.0, (1.6968, 55.53)),
    (-104.266, 1.5, (1.85478, 24.8)),
    (-156.094, 0.6, None),  # 15
    (0.0, 3.4, None),  # 16: stop
    (113.215, 1.2, (1.854, 40.39)),
    (24.921, 9.08, None),
    (67.113, 3.7, (1.72916, 54.68)),
    (-45.208, 0.2, None),  # 20
    (29.445, 4.61, (2.001, 29.13)),
    (-60.934, 1.2, (1.85478, 24.8)),
    (19.276, 1.83, None),
    (37.289, 2.7, (1.72916, 54.68)),
    (2981.268, 11.34, None),  # 25
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.71558e-05, -1.08272e-08, -3.91577e-11),
    4: (0.0, -2.61471e-06, -3.46749e-08, 1.55161e-11),
    17: (0.0, -6.0099e-06, 5.45326e-09, 0.0),
    18: (0.0, -1.4504e-09, 6.67983e-10, 0.0),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US9201219B2/table-76: camera lens, 10 elements, 90.05 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 90.05 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1237.863, 2.1, (1.8061, 40.7)),  # 1
    (42.391, 10.63, None),
    (60.652, 6.62, (1.8061, 33.3)),
    (-217.593, 3.03, None),
    (59.015, 9.0, (1.48749, 70.4)),  # 5
    (-111.786, 6.01, None),
    (-106.004, 2.32, (1.7495, 35.3)),
    (116.344, 4.65, None),
    (0.0, 7.23, None),  # 9: stop
    (-34.53, 2.0, (1.68893, 31.2)),  # 10
    (205.036, 8.53, (1.497, 81.6)),
    (-34.186, 1.66, None),
    (164.19, 5.34, (1.80139, 45.5)),
    (-82.539, 5.5, None),
    (799.831, 2.08, (1.762, 40.1)),  # 15
    (54.121, 3.19, None),
    (61.84, 6.24, (1.8061, 33.3)),
    (-85.825, 5.78, None),
    (-67.931, 1.69, (1.6727, 32.2)),
    (131.352, 70.747995, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 8.54e-07, 3.276e-10),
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

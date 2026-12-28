"""US8861085B2/example-7: camera lens, 7 elements, 35.48 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 35.48 / 2.05
HALF_FIELD = 31.37

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (87.691, 1.5, (1.51633, 64.1)),  # 1
    (18.94, 13.83, None),
    (0.0, 5.38, None),
    (31.052, 12.52, (1.7725, 49.6)),
    (-25.943, 1.49, (1.6398, 34.5)),  # 5
    (-122.37, 1.99, None),
    (0.0, 2.61, None),  # 7: stop
    (226.185, 1.15, (1.7725, 49.6)),
    (79.775, 6.46, None),
    (-16.669, 1.47, (1.69895, 30.1)),  # 10
    (74.368, 4.97, (1.804, 46.6)),
    (-21.842, 0.2, None),
    (-112.086, 2.7, (1.58313, 59.4)),
    (-42.096, 37.76, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -1.61591e-05, -1.80077e-08, -7.62243e-11),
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

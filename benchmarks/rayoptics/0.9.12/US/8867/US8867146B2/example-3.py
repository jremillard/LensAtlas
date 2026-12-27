"""US8867146B2/example-3: camera lens, 5 elements, 36.05 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 36.05 / 2.91
HALF_FIELD = 31.495

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.2747, 2.1, (1.6779, 54.89)),  # 1
    (14.111, 2.0, None),
    (19.7895, 2.65, (1.883, 40.76)),
    (79.4375, 0.7, None),
    (0.0, 3.6, None),  # 5
    (0.0, 4.2323, None),  # 6: stop
    (0.0, 3.27, None),
    (-11.4798, 1.95, (1.8081, 22.76)),
    (-26.9229, 5.3, (1.755, 52.32)),
    (-14.6124, 0.2, None),  # 10
    (147.415, 4.5, (1.59319, 67.87)),
    (-34.8052, 37.6932, None),
    (0.0, 2.11, (1.5168, 64.11)),
    (0.0, 1.0, (2, 14.111)),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.2287, -6.284e-05, -1.0445e-06, 1.1115e-08, -2.0188e-10),
    12: (-5.4403, -6.148e-06, 2.4888e-08, 0.0, 0.0),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl / 2}
# From surface 12, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

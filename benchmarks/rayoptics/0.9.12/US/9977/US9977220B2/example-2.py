"""US9977220B2/example-2: camera lens, 10 elements, 40 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 40 / 2.3
HALF_FIELD = 23.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.0, (1.51633, 64.1)),  # 1
    (0.0, 4.0, None),
    (-56.35, 2.5, (1.59522, 67.7)),
    (28.8, 5.26, None),
    (30.255, 6.72, (1.85478, 24.8)),  # 5
    (-89.027, 5.3, None),
    (-40.225, 1.5, (1.85478, 24.8)),
    (22.434, 7.35, (1.59522, 67.7)),
    (-52.004, 1.3, None),
    (0.0, 1.11, None),  # 10: stop
    (25.152, 8.15, (1.59522, 67.7)),
    (-42.481, 4.35, None),
    (-25.73, 2.0, (1.6134, 44.3)),
    (19.639, 6.34, (1.59522, 67.7)),
    (-184.458, 0.15, None),  # 15
    (40.933, 4.55, (1.84666, 23.9)),
    (367.01, 15.35, None),
    (-16.588, 2.5, (1.65412, 39.7)),
    (-135.429, 0.15, None),
    (49.956, 5.23, (1.90366, 31.3)),  # 20
    (506.948, 7.72, None),
    (0.0, 1.0, (1.51, 63)),
    (0.0, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 1.75209e-05, -3.68607e-08, -2.01974e-11, 5.43609e-14, -1.30678e-16),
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

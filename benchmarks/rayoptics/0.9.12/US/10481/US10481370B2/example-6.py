"""US10481370B2/example-6: camera lens, 7 elements, 1 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 1 / 2.88
HALF_FIELD = 38.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.2298, 0.0654, (1.57957, 53.74)),  # 1
    (0.5417, 0.3105, None),
    (0.6004, 0.1416, (1.7725, 49.62)),
    (1.5414, 0.1253, None),
    (0.0, 0.0681, None),  # 5: stop
    (0.8973, 0.1471, (1.883, 40.66)),
    (-0.6787, 0.0327, (1.69895, 30.13)),
    (1.5571, 0.1144, None),
    (-0.5235, 0.0381, (1.69895, 30.13)),
    (3.3903, 0.1117, (1.755, 52.34)),  # 10
    (-1.1441, 0.0109, None),
    (-2.1786, 0.0871, (1.7905, 44.98)),
    (-0.8906, 0.7, None),
    (0.0, 0.0512, (1.5168, 64.2)),
    (0.0, 0.0708, None),  # 15
    (0.0, 0.0381, (1.5168, 64.2)),
    (0.0, 0.0812, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 1.02354e+00, 3.25403e+00, 7.94663e+00, -3.18141e+01),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

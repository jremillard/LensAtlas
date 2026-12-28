"""US9977220B2/example-1: camera lens, 11 elements, 33.35 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 33.35 / 2.3
HALF_FIELD = 28.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.0, (1.51633, 64.1)),  # 1
    (0.0, 2.0, None),
    (74.105, 2.5, (1.43875, 94.9)),
    (23.902, 8.81, None),
    (-257.986, 2.5, (1.497, 81.5)),  # 5
    (46.595, 14.2, None),
    (36.182, 7.07, (1.85478, 24.8)),
    (-358.222, 14.27, None),
    (-39.018, 1.5, (1.85478, 24.8)),
    (22.835, 7.08, (1.59522, 67.7)),  # 10
    (-49.957, 1.31, None),
    (0.0, 0.49, None),  # 12: stop
    (27.871, 7.64, (1.59522, 67.7)),
    (-45.955, 7.26, None),
    (-26.107, 2.0, (1.65412, 39.7)),  # 15
    (21.324, 6.29, (1.59522, 67.7)),
    (-132.424, 3.64, None),
    (35.305, 6.75, (1.80809, 22.8)),
    (-127.887, 12.45, None),
    (-23.734, 2.5, (1.834, 37.2)),  # 20
    (-318.91, 0.68, None),
    (37.766, 4.46, (1.90366, 31.3)),
    (63.653, 7.99, None),
    (0.0, 1.0, (1.51, 63)),
    (0.0, 1.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.76765e-05, -1.57841e-08, -2.15323e-11, -1.316e-13, 1.65866e-16),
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

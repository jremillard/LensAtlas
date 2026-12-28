"""US9977220B2/example-3: camera lens, 11 elements, 32.13 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 32.13 / 2.3
HALF_FIELD = 28.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.0, (1.51633, 64.1)),  # 1
    (0.0, 2.0, None),
    (57.936, 2.5, (1.43875, 94.9)),
    (20.805, 12.44, None),
    (-99.353, 2.5, (1.497, 81.5)),  # 5
    (32.6, 8.21, None),
    (31.904, 7.36, (1.85478, 24.8)),
    (-266.663, 12.81, None),
    (-37.469, 1.5, (1.85478, 24.8)),
    (21.828, 8.21, (1.59522, 67.7)),  # 10
    (-37.801, 0.71, None),
    (0.0, 0.48, None),  # 12: stop
    (29.318, 8.75, (1.59522, 67.7)),
    (-50.014, 8.1, None),
    (-28.994, 2.0, (1.65412, 39.7)),  # 15
    (19.124, 6.59, (1.59522, 67.7)),
    (818.847, 0.19, None),
    (38.982, 5.76, (1.80809, 22.8)),
    (-97.219, 15.39, None),
    (-27.518, 2.5, (1.834, 37.2)),  # 20
    (-134.901, 0.15, None),
    (42.081, 4.46, (1.90366, 31.3)),
    (88.385, 11.39, None),
    (0.0, 1.0, (1.51, 63)),
    (0.0, 1.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.63931e-05, -2.13156e-09, 9.75212e-11, -5.27212e-13, 7.10561e-16),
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

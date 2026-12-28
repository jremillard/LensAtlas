"""US9977220B2/example-4: camera lens, 11 elements, 25.2 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 25.2 / 2.3
HALF_FIELD = 35.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.0, (1.51633, 64.1)),  # 1
    (0.0, 2.0, None),
    (59.284, 2.5, (1.59522, 67.7)),
    (24.02, 9.43, None),
    (-439.473, 2.5, (1.497, 81.5)),  # 5
    (30.963, 24.57, None),
    (48.918, 6.86, (1.85478, 24.8)),
    (-167.692, 17.66, None),
    (-58.295, 1.5, (1.85478, 24.8)),
    (26.123, 7.14, (1.59522, 67.7)),  # 10
    (-42.77, 1.1, None),
    (0.0, 0.47, None),  # 12: stop
    (23.514, 7.61, (1.497, 81.5)),
    (-65.975, 8.05, None),
    (-30.108, 2.0, (1.65412, 39.7)),  # 15
    (18.566, 5.89, (1.497, 81.5)),
    (453.844, 0.15, None),
    (33.973, 5.62, (1.80809, 22.8)),
    (-107.417, 14.2, None),
    (-24.817, 2.5, (1.834, 37.2)),  # 20
    (-62.995, 0.68, None),
    (35.061, 4.01, (1.90366, 31.3)),
    (47.048, 8.05, None),
    (0.0, 1.0, (1.51, 63)),
    (0.0, 1.5, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.75477e-05, 1.13382e-08, -5.29848e-11, -1.45868e-13, 2.76845e-16),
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

"""US8363333B2/table-21: camera lens, 12 elements, 60.76 mm, f/2.9. RayOptics 0.9.12.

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
EPD = 60.76 / 2.9
HALF_FIELD = 19.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.299, 1.5, (1.8208, 42.7)),  # 1
    (25.912, 3.783, None),
    (80.43, 4.143, (1.72916, 54.7)),
    (-91.355, 0.1, None),
    (94.26, 2.302, (1.60311, 60.7)),  # 5
    (323.327, 2.5, None),
    (82.011, 1.5, (1.58267, 46.6)),
    (23.851, 5.349, None),
    (-26.712, 1.5, (1.70154, 41.2)),
    (24.642, 8.404, (1.8061, 40.7)),  # 10
    (-28.553, 15.019, None),
    (0.0, 16.08, None),  # 12: stop
    (131.268, 3.671, (1.497, 81.6)),
    (-45.191, 0.1, None),
    (42.81, 5.274, (1.60311, 60.7)),  # 15
    (-39.214, 1.5, (1.84666, 23.8)),
    (-136.258, 1.809, None),
    (58.12, 1.5, (1.6935, 53.2)),
    (21.01, 4.458, None),
    (100.0, 1.5, (1.7725, 49.6)),  # 20
    (40.457, 1.717, None),
    (27.706, 2.406, (1.80518, 25.5)),
    (39.459, 39.566004, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.709e-06, -6.964e-10, 3.503e-11, -1.789e-14),
    18: (0.0, -9.601e-07, -1.336e-08, 9.001e-11, -2.465e-13),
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

"""US9261682B2/example-6: camera lens, 15 elements, 40.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 40.8 / 2.88
HALF_FIELD = 14.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.1028, 2.3, (1.90366, 31.32)),  # 1
    (50.5589, 0.77, None),
    (50.286, 9.56, (1.497, 81.54)),
    (-268.1012, 0.15, None),
    (50.9358, 7.09, (1.497, 81.54)),  # 5
    (435.6754, 1.0, None),
    (135.7187, 4.83, (1.91082, 35.25)),
    (-44.3532, 1.6, (1.6968, 55.53)),
    (22.022, 2.51, (1.92286, 18.9)),
    (27.5103, 4.81, None),  # 10
    (-33.5645, 1.5, (1.91082, 35.25)),
    (96.0071, 36.772, None),
    (0.0, 1.25, None),  # 13: stop
    (25.2663, 4.02, (1.72, 41.98)),
    (63.0228, 4.62, None),  # 15
    (21.6993, 5.14, (1.497, 81.54)),
    (917.3736, 0.21, None),
    (150.9604, 1.3, (1.90366, 31.32)),
    (21.4446, 0.72, None),
    (22.879, 3.3, (1.497, 81.54)),  # 20
    (43.6271, 0.77, None),
    (16.1524, 4.84, (1.58313, 59.38)),
    (-150.0281, 2.324, None),
    (-89.8561, 1.2, (1.8061, 40.92)),
    (16.2721, 3.341, None),  # 25
    (47.5311, 2.07, (1.92286, 20.88)),
    (96.4449, 7.492, None),
    (198.8617, 3.43, (1.7432, 49.34)),
    (-54.0459, 29.525, None),
    (0.0, 4.0, (1.51633, 64.14)),  # 30
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.6222, -3.8497e-05, 1.9927e-09, -1.5528e-09, 7.7231e-12),
    23: (0.0, 4.4637e-05, 1.4329e-07, -1.6623e-09, 1.9521e-11),
    25: (-1.0646, 4.2772e-06, -9.2262e-09, -1.0765e-10, 0.0),
    29: (4.7637, 3.1439e-06, 7.8968e-09, 0.0, 0.0),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

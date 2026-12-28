"""US12838425B2/example-3: camera lens, 12 elements, 24.34 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 24.34 / 1.8
HALF_FIELD = 37.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (68.591, 1.3, (1.8515, 40.8)),  # 1
    (23.921, 8.81, None),
    (216.106, 1.22, (1.497, 81.5)),
    (23.0, 8.95, (1.883, 40.8)),
    (224.462, 0.19, None),  # 5
    (34.721, 1.99, (2.001, 29.1)),
    (44.344, 0.19, None),
    (44.356, 1.99, (1.497, 81.5)),
    (25.687, 8.59, None),
    (21.924, 1.29, (1.497, 81.5)),  # 10
    (15.85, 7.1, None),
    (0.0, 3.74, None),  # 12: stop
    (-55.083, 8.57, (1.497, 81.5)),
    (-15.165, 1.16, (1.85478, 24.8)),
    (-28.994, 7.49, None),  # 15
    (55.8, 11.13, (1.497, 81.5)),
    (-30.538, 2.01, None),
    (181.35, 5.25, (1.804, 46.5)),
    (-68.044, 2.41, None),
    (123.519, 10.33, (1.804, 46.5)),  # 20
    (-26.172, 1.2, (1.6134, 44.3)),
    (23.632, 23.58, None),
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -4.84049e-06, 6.66659e-09, -9.57538e-11, 3.49919e-13, -7.42226e-16),
    19: (0.0, 6.01015e-06, 5.60753e-09, -4.96845e-11, 1.97676e-13, -4.44356e-16),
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
# From surface 22, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[21:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

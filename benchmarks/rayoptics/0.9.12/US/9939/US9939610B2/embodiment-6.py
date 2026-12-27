"""US9939610B2/embodiment-6: wide-angle lens, 4 elements, 2.063 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 2.063 / 2.05
HALF_FIELD = 58.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-104.4047, 0.7853, (1.5336, 56.2)),  # 1
    (1.2885, 1.2601, None),
    (9.8078, 2.434, (1.84666, 23.8)),
    (-5.6828, 0.05, None),
    (0.0, 0.1, None),  # 5: stop
    (3.0861, 0.7035, (1.6345, 23.9)),
    (0.8501, 2.9625, (1.5336, 56.2)),
    (-2.4597, 2.598, None),
    (0.0, 0.3, (1.5168, 64.1)),
    (0.0, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (793.198, -6.88724e-03, 7.02815e-04, -2.0975e-05, 0.0, 0.0),
    2: (-0.622825, -8.16408e-03, -7.77818e-03, 1.15007e-03, 0.0, 0.0),
    6: (-4.44965, -4.49863e-03, 8.75524e-03, -5.8504e-03, 2.06144e-03, 0.0),
    7: (-0.842346, -1.11613e-01, -3.49974e-02, 6.32611e-02, -3.54244e-02, 7.17991e-03),
    8: (-4.10766, -9.65269e-03, 3.41264e-03, 4.78463e-04, -1.01991e-04, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

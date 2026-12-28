"""US9405108B2/example-3: camera lens, 15 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 10 / 2.5
HALF_FIELD = 31.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.4548, 5.139, (1.62299, 58.16)),  # 1
    (449.9823, 0.053, None),
    (33.6464, 1.073, (1.618, 63.33)),
    (16.942, 6.722, None),
    (-96.1192, 0.858, (1.8, 29.84)),  # 5
    (28.6256, 21.069, None),
    (-61.4227, 2.148, (1.618, 63.33)),
    (40.3354, 8.47, None),
    (-90.4267, 2.148, (1.6134, 44.27)),
    (-26.191, 16.083, None),  # 10
    (23.6952, 2.49, (1.62004, 36.26)),
    (145.1646, 0.0, None),
    (22.5174, 0.805, (1.497, 81.54)),
    (16.1394, 24.258, None),
    (0.0, 7.381, None),  # 15: stop
    (115.8703, 3.752, (1.497, 81.54)),
    (-14.833, 0.054, None),
    (-14.8044, 1.611, (1.84501, 43.5)),
    (-20.776, 0.268, None),
    (24.8007, 0.268, (1.52771, 41.85)),  # 20
    (35.174, 0.536, (1.84499, 39.4)),
    (18.1974, 2.746, None),
    (-11.8592, 1.617, (1.82521, 45.48)),
    (40.1636, 3.549, (1.497, 81.54)),
    (-18.0499, 0.591, None),  # 25
    (131.9405, 4.852, (1.497, 81.54)),
    (-16.1881, 0.269, None),
    (35.7619, 2.975, (1.497, 81.54)),
    (-97.0667, 9.663, None),
    (0.0, 37.576, (1.51633, 64.14)),  # 30
    (0.0, 1.61, (1.50847, 61.19)),
    (0.0, 0.004451, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-4.0102846, 2.4570443e-05, -1.406127e-07, 1.1295324e-09, -2.1103229e-11),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

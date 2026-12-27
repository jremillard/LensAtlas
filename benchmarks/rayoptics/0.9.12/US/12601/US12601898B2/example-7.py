"""US12601898B2/example-7: telephoto lens, 14 elements, 145.66 mm, f/8.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 145.66 / 8.25
HALF_FIELD = 10.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.7942, 1.5004, (1.91082, 35.25)),  # 1
    (108.7645, 0.0997, None),
    (24.2556, 2.9593, (1.497, 81.54)),
    (783.5374, 1.3941, None),
    (-79.0677, 1.5001, (1.64, 60.21)),  # 5
    (383.3119, 0.65, (1.59833, 20.31)),
    (490.4342, 1.8522, None),
    (42.0909, 1.6651, (1.90366, 31.32)),
    (17.183, 3.1591, (1.497, 81.54)),
    (-101.4058, 2.8157, None),  # 10
    (0.0, 2.0738, None),  # 11: stop
    (31.0121, 2.7441, (1.74693, 51.01)),
    (15.0369, 2.5103, (1.56732, 42.81)),
    (24.106, 8.7158, None),
    (-78.5559, 1.8375, (1.85025, 30.05)),  # 15
    (-10.7712, 1.5099, (1.816, 46.55)),
    (22.9573, 1.9919, None),
    (24.2583, 4.1493, (1.60342, 38.01)),
    (-13.2263, 1.5005, (1.788, 47.52)),
    (47.0185, 5.9424, None),  # 20
    (47.2146, 6.3316, (1.62004, 36.26)),
    (-29.7474, 3.6742, None),
    (-25.8573, 1.3996, (1.94595, 17.98)),
    (-54.7644, 32.0661, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 0.082348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    7: (0.0, -2.1272702e-06, -3.1648017e-08, 1.0381418e-09, -8.9155235e-12, -3.401735e-13, 8.9702198e-15, -7.6335774e-17, 2.6597878e-19, -8.1110642e-22),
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

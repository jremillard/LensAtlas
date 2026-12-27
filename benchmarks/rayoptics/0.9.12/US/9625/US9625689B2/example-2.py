"""US9625689B2/example-2: camera lens, 15 elements, 27.99 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 27.99 / 1.45
HALF_FIELD = 38.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.583, 2.4, (1.741, 52.67)),  # 1
    (30.054, 6.93, None),
    (68.341, 2.1, (1.7725, 49.6)),
    (36.441, 0.2, (1.55389, 38.09)),
    (33.585, 12.5, None),  # 5
    (-176.482, 3.98, (1.744, 44.79)),
    (-61.111, 1.3, (1.52599, 53.31)),
    (-288.957, 0.2, None),
    (150.265, 5.5, (1.74806, 50)),
    (-78.414, 5.0, None),  # 10
    (-63.966, 1.3, (1.48749, 70.4)),
    (68.577, 2.82, (1.834, 37.16)),
    (186.927, 7.81, None),
    (39.297, 4.23, (1.6968, 55.52)),
    (103.599, 0.2, None),  # 15
    (39.021, 6.42, (1.6968, 55.52)),
    (-148.831, 0.2, None),
    (113.771, 1.3, (1.61266, 44.46)),
    (26.212, 5.0, None),
    (0.0, 7.01, None),  # 20: stop
    (-22.122, 1.3, (1.78472, 25.68)),
    (49.85, 5.35, (1.7725, 49.6)),
    (-53.784, 1.79, None),
    (407.632, 6.0, (1.755, 52.31)),
    (-36.823, 0.2, None),  # 25
    (-51.964, 4.18, (1.7725, 49.61)),
    (-31.344, 38.118181, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.984, 8.67227e-07, -2.6224e-10, -1.5884e-12),
    23: (-20.8758, -9.08714e-07, 5.51987e-08, -7.9705e-11),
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

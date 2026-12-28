"""US8970968B2/table-22: camera lens, 8 elements, 8.5 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 8.5 / 1.9
HALF_FIELD = 30.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.952, 0.8, (1.6968, 55.5)),  # 1
    (6.34, 2.841, None),
    (-17.785, 0.8, (1.59551, 39.2)),
    (10.006, 5.45, (1.883, 40.8)),
    (-24.662, 0.1, None),  # 5
    (8.651, 3.127, (1.7725, 49.6)),
    (-14.882, 0.8, (1.59551, 39.2)),
    (247.553, 1.222, None),
    (0.0, 1.8, None),  # 9: stop
    (-9.067, 0.936, (1.76182, 26.6)),  # 10
    (5.614, 3.526, (1.75501, 51.2)),
    (-54.579, 1.39, None),
    (14.11, 2.126, (1.8061, 40.7)),
    (-27.416, 4.985, None),
    (0.0, 0.55, (1.5168, 64.2)),  # 15
    (0.0, 0.62, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.529094, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 2.843e-04, 2.922e-05, -3.328e-07),
    13: (0.0, -3.866e-04, 7.369e-06, 8.788e-08),
    14: (0.0, -1.519e-04, -5.426e-06, 3.112e-07),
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

"""US9001440B2/table-5: camera lens, 10 elements, 57.3 mm, f/2.9. RayOptics 0.9.12.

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
EPD = 57.3 / 2.9
HALF_FIELD = 21.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-617.864, 1.3, (1.72, 46)),  # 1
    (27.595, 2.81, None),
    (27.544, 6.02, (1.7725, 49.6)),
    (-90.28, 0.23, None),
    (25.506, 3.9, (1.8042, 46.5)),  # 5
    (77.524, 0.8, None),
    (1665.406, 1.2, (1.54072, 47.2)),
    (19.968, 3.4, None),
    (0.0, 3.0, None),  # 9: stop
    (-24.803, 1.2, (1.56732, 42.8)),  # 10
    (22.251, 4.33, (1.497, 81.6)),
    (-170.272, 0.2, None),
    (43.161, 4.59, (1.55332, 71.7)),
    (-29.414, 3.02, None),
    (-210.171, 1.2, (1.55332, 71.7)),  # 15
    (34.532, 5.92, None),
    (67.511, 5.06, (1.8042, 46.5)),
    (-48.991, 0.85, None),
    (-42.109, 1.2, (1.69895, 30)),
    (-142.815, 39.812348, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.311e-05, 2.122e-08),
    15: (0.0, 2.714e-06, 1.18e-09),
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

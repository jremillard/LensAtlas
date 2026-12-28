"""US9201219B2/table-79: camera lens, 10 elements, 89.42 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 89.42 / 2.88
HALF_FIELD = 21.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2000.0, 2.1, (1.8042, 46.5)),  # 1
    (41.936, 11.95, None),
    (62.301, 6.62, (1.834, 37.3)),
    (-244.596, 3.03, None),
    (58.976, 9.0, (1.497, 81.6)),  # 5
    (-112.192, 6.0, None),
    (-109.325, 2.32, (1.70154, 41.2)),
    (102.768, 4.19, None),
    (0.0, 8.34, None),  # 9: stop
    (-34.405, 2.0, (1.71736, 29.5)),  # 10
    (1257.628, 8.53, (1.497, 81.6)),
    (-33.94, 0.33, None),
    (167.258, 5.34, (1.80139, 45.5)),
    (-84.808, 5.5, None),
    (240.443, 2.0, (1.72342, 38)),  # 15
    (53.119, 4.71, None),
    (58.351, 6.24, (1.64769, 33.8)),
    (-82.972, 6.82, None),
    (-65.134, 1.69, (1.62004, 36.3)),
    (130.44, 67.68332, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 9.994e-07, 4.657e-10),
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

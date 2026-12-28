"""US9201219B2/table-21: camera lens, 11 elements, 88.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 88.8 / 2.88
HALF_FIELD = 21.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (658.496, 2.0, (1.72916, 54.7)),  # 1
    (43.844, 18.04, None),
    (57.724, 7.37, (1.8042, 46.5)),
    (-8802.094, 2.99, None),
    (91.086, 5.95, (1.497, 81.6)),  # 5
    (-182.284, 9.25, None),
    (-269.188, 1.45, (1.64769, 33.8)),
    (34.65, 4.56, (1.84666, 23.8)),
    (72.895, 6.2, None),
    (0.0, 6.1, None),  # 10: stop
    (-48.574, 1.4, (1.71736, 29.5)),
    (43.801, 8.04, (1.497, 81.6)),
    (-66.443, 0.25, None),
    (69.46, 6.34, (1.80139, 45.5)),
    (-83.906, 5.68, None),  # 15
    (0.0, 1.5, (1.56883, 56)),
    (54.405, 4.87, None),
    (169.367, 4.26, (1.8061, 33.3)),
    (-119.653, 2.98, None),
    (-506.702, 1.45, (1.6398, 34.6)),  # 20
    (156.398, 78.011858, None),
]

ASPHERES = {  # surface: K, A4
    15: (0.0, 1.67e-06),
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

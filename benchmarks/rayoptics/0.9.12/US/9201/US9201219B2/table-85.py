"""US9201219B2/table-85: camera lens, 10 elements, 89.69 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 89.69 / 2.88
HALF_FIELD = 21.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1983.218, 2.1, (1.7725, 49.6)),  # 1
    (41.543, 12.48, None),
    (63.357, 6.97, (1.834, 37.3)),
    (-276.955, 3.03, None),
    (63.077, 10.0, (1.497, 81.6)),  # 5
    (-101.306, 6.01, None),
    (-95.007, 1.5, (1.6727, 32.2)),
    (119.475, 6.09, None),
    (0.0, 6.98, None),  # 9: stop
    (-35.048, 1.5, (1.68893, 31.2)),  # 10
    (-1097.973, 7.49, (1.497, 81.6)),
    (-34.507, 0.25, None),
    (200.394, 5.33, (1.80139, 45.5)),
    (-80.342, 5.5, None),
    (-524.733, 1.5, (1.7433, 49.2)),  # 15
    (52.116, 3.27, None),
    (60.636, 6.92, (1.70154, 41.2)),
    (-75.048, 8.93, None),
    (-64.231, 1.5, (1.59551, 39.2)),
    (283.354, 67.040501, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.109e-06, 4.896e-10),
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

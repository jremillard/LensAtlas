"""US8363333B2/table-9: camera lens, 12 elements, 89.52 mm, f/2.9. RayOptics 0.9.12.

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
EPD = 89.52 / 2.9
HALF_FIELD = 21.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.821, 3.3, (1.80139, 45.5)),  # 1
    (36.034, 11.412, None),
    (339.159, 5.307, (1.72916, 54.7)),
    (-125.685, 3.212, None),
    (78.475, 5.315, (1.60311, 60.7)),  # 5
    (-6700.464, 4.0, None),
    (3268.564, 1.9, (1.56883, 56)),
    (41.96, 8.059, None),
    (-49.199, 4.99, (1.70154, 41.2)),
    (45.823, 13.058, (1.83481, 42.7)),  # 10
    (-50.103, 18.019, None),
    (0.0, 31.162, None),  # 12: stop
    (216.108, 5.019, (1.497, 81.6)),
    (-71.779, 0.1, None),
    (74.031, 6.864, (1.60311, 60.7)),  # 15
    (-69.998, 3.256, (1.84666, 23.8)),
    (-837.79, 2.5, None),
    (172.777, 1.9, (1.72342, 38)),
    (41.56, 2.779, None),
    (117.629, 1.9, (1.60311, 60.7)),  # 20
    (50.196, 1.85, None),
    (47.851, 4.587, (1.80518, 25.5)),
    (117.265, 69.773009, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 4.551e-07, -5.499e-11, 1.475e-13),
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

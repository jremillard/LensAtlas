"""US12386162B2/example-1: camera lens, 10 elements, 51.59 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 51.59 / 1.85
HALF_FIELD = 22.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-37.21999, 1.8, (1.60342, 38)),  # 1
    (-301.75553, 2.422, None),
    (-50.10561, 3.35, (1.49782, 82.6)),
    (-32.5731, 0.2, None),
    (45.59156, 5.05, (1.8208, 42.7)),  # 5
    (-214.20431, 0.2, None),
    (24.72595, 7.194, (1.59319, 67.9)),
    (-5040.3805, 0.1, None),
    (1752.7868, 1.0, (1.60342, 38)),
    (18.45027, 5.608, None),  # 10
    (0.0, 15.367, None),  # 11: stop
    (-23.43011, 1.0, (1.6727, 32.2)),
    (-582.82234, 0.2, None),
    (127.87476, 4.35, (1.8208, 42.7)),
    (-43.94757, 1.95, None),  # 15
    (-157.95993, 5.6, (1.603, 65.4)),
    (-28.8515, 3.0, None),
    (-374.08672, 3.2, (2.001, 29.1)),
    (-68.25108, 4.109, None),
    (-36.81307, 1.5, (1.69895, 30.1)),  # 20
    (177.0, 11.0, None),
    (0.0, 1.6, (1.5168, 63.9)),
    (0.0, 0.999, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -1.10646e-06, -5.14585e-10),
    6: (0.0, 3.82437e-07, -2.48354e-10),
    14: (0.0, 2.59966e-06, 2.7857e-09),
    15: (0.0, 9.97453e-06, 1.00933e-08),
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
# From surface 21, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[20:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

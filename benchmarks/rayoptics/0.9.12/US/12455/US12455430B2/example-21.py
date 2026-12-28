"""US12455430B2/example-21: camera lens, 14 elements, 36 mm, f/1.42. RayOptics 0.9.12.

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
EPD = 36 / 1.42
HALF_FIELD = 31.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2103.9132, 2.0, (1.67884, 31.5)),  # 1
    (35.70457, 7.893, None),
    (323.10172, 2.5, (1.49086, 69.1)),
    (67.22138, 5.5, (1.94595, 18)),
    (787.71792, 7.911, None),  # 5
    (-39.04627, 2.0, (1.69166, 30.1)),
    (213.89102, 0.1, None),
    (137.58827, 12.0, (1.85135, 40.1)),
    (-47.56574, 0.2, None),
    (39.72534, 7.0, (1.83481, 42.7)),  # 10
    (181.9405, 2.13, None),
    (117.83429, 1.5, (1.7552, 27.6)),
    (23.80746, 9.0, (1.59319, 67.9)),
    (183.46004, 3.5, None),
    (0.0, 16.614, None),  # 15: stop
    (-34.21404, 1.0, (1.6727, 32.2)),
    (-122.91319, 2.0, None),
    (-86.16442, 3.5, (1.77377, 47.2)),
    (-48.56224, 2.416, None),
    (1800.154, 5.5, (1.59319, 67.9)),  # 20
    (-42.45537, 0.5, None),
    (-100.0, 6.5, (1.59319, 67.9)),
    (-30.05033, 0.5, None),
    (39.40559, 3.0, (1.94595, 18)),
    (34.37457, 9.136, None),  # 25
    (-44.57372, 1.5, (1.64769, 33.7)),
    (0.0, 7.0, None),
    (0.0, 1.6, (1.5168, 63.9)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.90875e-07, 5.99792e-10, -1.78965e-12, 1.89102e-15),
    9: (0.0, 5.52339e-07, 1.1382e-09, -1.99242e-12, 2.23323e-15),
    18: (0.0, -1.62045e-05, -1.75085e-08, 3.19334e-11, -3.05989e-13),
    26: (0.0, -1.48857e-06, -3.936e-09, 2.22864e-12, -4.82017e-14),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12386162B2/example-17: camera lens, 12 elements, 36.05 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 36.05 / 1.85
HALF_FIELD = 31.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-500.0, 2.0, (1.5927, 35.3)),  # 1
    (27.30135, 8.716, None),
    (60.4632, 3.84, (1.94594, 18)),
    (220.11217, 9.742, None),
    (-29.41908, 1.659, (1.77377, 47.2)),  # 5
    (-33.35969, 1.884, None),
    (47.17368, 10.592, (1.76801, 49.2)),
    (-60.9701, 0.2, None),
    (27.06671, 6.869, (1.59319, 67.9)),
    (-38.4061, 1.5, (1.69895, 30.1)),  # 10
    (22.53254, 3.899, None),
    (0.0, 5.722, None),  # 12: stop
    (0.0, 2.7, None),
    (-20.48042, 1.1, (1.64769, 33.7)),
    (-452.00052, 0.648, None),  # 15
    (80.79578, 4.788, (1.77377, 47.2)),
    (-31.41145, 0.568, None),
    (-137.97943, 6.4, (1.49782, 82.6)),
    (-21.82018, 2.5, None),
    (-72.37319, 4.704, (1.94594, 18)),  # 20
    (-25.72015, 1.9, (1.80518, 25.4)),
    (-96.08935, 2.66, None),
    (-34.82473, 1.9, (1.64769, 33.7)),
    (0.0, 10.5, None),
    (0.0, 1.6, (1.5168, 64.1)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.02986e-07, 4.20882e-09, -1.01963e-11, 2.17897e-14),
    7: (0.0, -2.57635e-07, 3.44388e-09, -9.56027e-12, 7.45193e-15),
    16: (0.0, -2.53184e-06, 4.68537e-08, -1.77268e-11, -7.02284e-13),
    17: (0.0, 2.23902e-05, 1.94868e-08, 4.29642e-10, -1.80787e-12),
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

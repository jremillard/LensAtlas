"""US12455430B2/example-19: camera lens, 12 elements, 36.05 mm, f/1.87. RayOptics 0.9.12.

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
EPD = 36.05 / 1.87
HALF_FIELD = 31.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-500.0, 2.0, (1.5927, 35.3)),  # 1
    (26.4474, 11.431, None),
    (54.58955, 3.977, (1.94594, 18)),
    (151.93034, 2.197, None),
    (0.0, 0.0, None),  # 5
    (0.0, 10.067, None),
    (40.90811, 5.557, (1.76801, 49.2)),
    (-104.02802, 0.2, None),
    (29.51647, 6.609, (1.59319, 67.9)),
    (-42.76988, 1.5, (1.69895, 30.1)),  # 10
    (23.53316, 6.21, None),
    (0.0, 4.594, None),  # 12: stop
    (0.0, 2.09, (1.49782, 82.6)),
    (-74.673, 2.012, None),
    (-18.81061, 1.1, (1.64769, 33.7)),  # 15
    (-248.50402, 1.512, None),
    (118.78898, 4.866, (1.77377, 47.2)),
    (-28.64501, 0.2, None),
    (-125.10532, 6.4, (1.49782, 82.6)),
    (-22.16547, 2.5, None),  # 20
    (-66.18341, 4.709, (1.94594, 18)),
    (-24.96921, 1.9, (1.80518, 25.4)),
    (-199.98195, 2.935, None),
    (-38.28094, 1.9, (1.64769, 33.7)),
    (0.0, 10.5, None),  # 25
    (0.0, 1.6, (1.5168, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 3.16584e-07, 2.6039e-09, -1.78975e-11, 5.41316e-14),
    8: (0.0, 4.344e-08, -4.51994e-10, -7.8008e-12, 3.78367e-14),
    17: (0.0, -3.61366e-06, 5.25325e-08, -5.32628e-12, 1.1702e-14),
    18: (0.0, 2.00858e-05, 3.18374e-08, 2.71615e-10, -4.03272e-13),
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

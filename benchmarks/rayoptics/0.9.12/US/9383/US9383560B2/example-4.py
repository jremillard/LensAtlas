"""US9383560B2/example-4: camera lens, 16 elements, 1 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1 / 1.6
HALF_FIELD = 35.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.3287, 0.2492, (1.491, 57.58)),  # 1: stop
    (8.1491, 0.2339, None),
    (2.9592, 0.1402, (1.497, 81.54)),
    (1.7309, 0.8297, None),
    (0.0, 0.1298, (1.58913, 61.14)),  # 5
    (8.8492, 0.3419, None),
    (-4.5678, 0.1194, (1.69895, 30.13)),
    (3.9386, 2.3404, None),
    (-84.6941, 0.3466, (1.7859, 44.2)),
    (-5.2072, 0.0748, None),  # 10
    (5.2341, 0.309, (1.804, 46.57)),
    (32.302, 0.6086, None),
    (3.8444, 0.4456, (1.7725, 49.6)),
    (-7.5476, 0.1043, (1.56384, 60.67)),
    (7.5109, 0.6779, None),  # 15
    (-11.0474, 0.0957, (1.713, 53.87)),
    (4.0961, 1.4996, None),
    (4.39, 0.0609, (1.80518, 25.42)),
    (2.4063, 0.0792, None),
    (5.8584, 0.2076, (1.7859, 44.2)),  # 20
    (-3.6972, 0.0972, None),
    (-1.7814, 0.0919, (1.7552, 27.51)),
    (2.387, 0.3433, (1.618, 63.33)),
    (-2.6657, 0.4089, None),
    (7.5621, 0.3028, (1.497, 81.54)),  # 25
    (-4.3593, 0.0155, None),
    (20.944, 0.1736, (1.80518, 25.42)),
    (-18.6908, 0.0662, None),
    (7.4413, 0.3118, (1.713, 53.87)),
    (-4.8936, 0.8487, None),  # 30
    (0.0, 1.5057, (1.51633, 64.14)),
    (0.0, 0.000053, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A15
    1: (72.8661, 1.30502e-02, -1.89938e-03, -3.2127e-04, -4.1466e-04, 4.07749e-05, -4.12321e-06, 1.09323e-06, -2.8668e-06, 1.32671e-06, -6.03375e-08, -1.04471e-07, -1.26103e-08),
    2: (-1.334758, 3.45078e-03, 2.99205e-04, -4.42507e-04, -5.67211e-04, -3.15817e-04, 1.58873e-04, -3.5091e-06, -2.76271e-06, 4.94952e-07, -1.65721e-07, 1.78761e-07, -7.82885e-08),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

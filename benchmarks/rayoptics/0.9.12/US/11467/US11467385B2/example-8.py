"""US11467385B2/example-8: telephoto lens, 17 elements, 118.66 mm, f/2.92. RayOptics 0.9.12.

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
EPD = 118.66 / 2.92
HALF_FIELD = 10.33

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (309.543, 6.87, (1.60342, 38)),  # 1
    (-56.853, 1.5, (1.91082, 35.3)),
    (-337.4, 0.2, None),
    (706.618, 4.04, (1.59282, 68.6)),
    (-103.752, 0.19, None),  # 5
    (36.947, 3.8, (1.78472, 25.7)),
    (61.026, 4.2, None),
    (45.266, 1.29, (2.00069, 25.5)),
    (28.449, 24.22, None),
    (31.551, 1.19, (2.00069, 25.5)),  # 10
    (23.542, 5.24, (1.59522, 67.7)),
    (122.935, 0.29, None),
    (39.982, 3.78, (1.59522, 67.7)),
    (-576.65, 0.47, None),
    (0.0, 2.03, None),  # 15: stop
    (-46.435, 1.2, (1.8044, 39.6)),
    (30.267, 3.88, None),
    (-2325.853, 3.71, (1.74077, 27.8)),
    (-32.818, 2.99, (1.48749, 70.2)),
    (-26.802, 7.28, None),  # 20
    (-80.286, 4.5, (1.91082, 35.3)),
    (-17.723, 1.07, (1.60342, 38)),
    (76.812, 17.18, None),
    (-20.525, 1.19, (1.91082, 35.3)),
    (-75.757, 1.44, (1.85896, 22.7)),  # 25
    (-66.498, 1.18, None),
    (37.095, 4.0, (1.8081, 22.8)),
    (55.754, 4.51, (1.51633, 64.1)),
    (-314.637, 22.22, None),
    (0.0, 1.5, (1.51633, 64.1)),  # 30
    (0.0, 0.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    27: (0.0, -7.61233e-06, 7.2539e-09, -5.55141e-12),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

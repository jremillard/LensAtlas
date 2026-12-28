"""US11256062B2/example-4: telephoto lens, 17 elements, 109.58 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 109.58 / 2.92
HALF_FIELD = 11.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (79.793, 5.27, (1.497, 81.5)),  # 1
    (-312.91, 0.15, None),
    (57.058, 5.24, (1.76385, 48.5)),
    (-864.124, 1.6, (1.85478, 24.8)),
    (64.788, 0.14, None),  # 5
    (44.013, 5.52, (1.4971, 81.6)),
    (-177.556, 1.19, None),
    (151.443, 1.1, (1.72916, 54.7)),
    (30.762, 4.86, None),
    (-84.909, 1.1, (1.59349, 67)),  # 10
    (39.902, 2.6, (1.95906, 17.5)),
    (77.076, 23.3, None),
    (0.0, 1.62, None),  # 13: stop
    (233.437, 1.93, (1.43387, 95.1)),
    (-1499.976, 28.81, None),  # 15
    (311.326, 5.5, (1.43875, 94.7)),
    (-34.375, 1.2, (1.90043, 37.4)),
    (-48.4, 19.57, None),
    (177.221, 5.95, (1.43387, 95.1)),
    (-61.557, 0.0, None),  # 20
    (116.103, 5.6, (1.55032, 75.5)),
    (-81.684, 1.0, (2.0509, 26.9)),
    (-169.142, 15.55, None),
    (-105.477, 3.73, (2.00069, 25.5)),
    (-47.37, 1.3, (1.497, 81.5)),  # 25
    (151.951, 4.32, None),
    (-42.369, 1.5, (1.72916, 54.7)),
    (111.159, 0.15, None),
    (48.618, 4.0, (1.43875, 94.7)),
    (90.968, 21.2, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.55343e-07, -5.08149e-10, 1.5036e-12, -5.65017e-15),
    7: (0.0, 2.62452e-06, -1.41166e-09, 6.43676e-13, -2.18295e-15),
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

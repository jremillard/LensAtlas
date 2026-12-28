"""US11092780B2/data-4: camera lens, 15 elements, 83 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 83 / 1.24
HALF_FIELD = 14.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (85.893, 5.13, (1.90043, 37.4)),  # 1
    (152.532, 0.4, None),
    (105.018, 10.32, (1.43875, 94.7)),
    (-436.487, 2.8, (1.65412, 39.7)),
    (83.234, 15.17, None),  # 5
    (49.831, 9.34, (1.59522, 67.7)),
    (192.004, 0.4, None),
    (42.117, 9.43, (1.59522, 67.7)),
    (136.933, 5.71, None),
    (81.733, 2.0, (1.72047, 34.7)),  # 10
    (26.954, 10.32, None),
    (0.0, 5.33, None),  # 12: stop
    (-53.697, 1.49, (1.6727, 32.1)),
    (69.268, 1.0, (1.53876, 44.7)),
    (116.26, 7.44, (1.883, 40.8)),  # 15
    (-42.531, 1.5, None),
    (-39.099, 1.58, (1.61293, 37)),
    (50.782, 7.03, (1.91082, 35.3)),
    (-116.755, 1.5, None),
    (156.232, 8.34, (1.883, 40.8)),  # 20
    (-45.295, 1.67, (1.64769, 33.8)),
    (132.087, 4.93, None),
    (-57.767, 1.8, (1.59551, 39.2)),
    (412.298, 0.5, None),
    (102.816, 3.82, (1.90043, 37.4)),  # 25
    (-748.949, 11.73, None),
    (0.0, 2.3, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.21529e-06, -6.51574e-11, 1.97966e-13),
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

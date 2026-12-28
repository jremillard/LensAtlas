"""US11782252B2/example-1: wide-angle lens, 14 elements, 18.54 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 18.54 / 1.85
HALF_FIELD = 49.409

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (87.534, 3.63, (2.001, 29.1)),  # 1
    (174.045, 0.25, None),
    (85.847, 2.3, (1.883, 40.8)),
    (17.994, 8.44, None),
    (79.201, 2.0, (1.58313, 59.4)),  # 5
    (18.631, 6.73, None),
    (38.819, 4.59, (1.963, 24.1)),
    (-399.688, 6.69, None),
    (-29.653, 1.15, (1.5927, 35.3)),
    (104.068, 1.8, None),  # 10
    (54.406, 3.5, (2.001, 29.1)),
    (-72.063, 4.7, None),
    (0.0, 5.34, None),  # 13: stop
    (56.675, 6.43, (1.497, 81.5)),
    (-17.7, 0.8, (2.00272, 19.3)),  # 15
    (191.339, 0.3, None),
    (28.557, 1.0, (1.963, 24.1)),
    (17.548, 7.23, (1.713, 53.9)),
    (-60.601, 2.89, None),
    (37.284, 4.55, (1.98612, 16.5)),  # 20
    (-98.995, 5.32, None),
    (-72.09, 1.3, (1.69895, 30.1)),
    (79.649, 3.8, None),
    (-77.183, 1.7, (1.88202, 37.2)),
    (86.812, 0.15, None),  # 25
    (36.34, 7.0, (1.497, 81.5)),
    (-138.658, 12.23, None),
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 4.85327e-06, -8.52073e-08, 2.83672e-10, -4.82069e-13),
    6: (0.0, -2.49473e-05, -1.68237e-07, 3.81613e-10, -1.10838e-12),
    24: (0.0, -4.59053e-05, -5.93749e-08, -4.47509e-10, 0.0),
    25: (0.0, 1.28334e-05, 3.65924e-08, -1.48455e-10, 0.0),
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

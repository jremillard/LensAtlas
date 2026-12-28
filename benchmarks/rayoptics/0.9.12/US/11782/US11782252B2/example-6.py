"""US11782252B2/example-6: wide-angle lens, 12 elements, 21.36 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 21.36 / 1.85
HALF_FIELD = 45.368

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.625, 2.3, (1.883, 40.8)),  # 1
    (19.973, 9.65, None),
    (97.209, 2.0, (1.58313, 59.4)),
    (21.326, 7.63, None),
    (36.738, 5.31, (2.00069, 25.5)),  # 5
    (480.286, 9.06, None),
    (-30.454, 1.15, (1.5927, 35.3)),
    (69.634, 1.8, None),
    (47.02, 4.26, (2.001, 29.1)),
    (-71.406, 2.84, None),  # 10
    (0.0, 2.28, None),  # 11: stop
    (37.424, 6.7, (1.497, 81.5)),
    (-22.021, 1.2, (2.00272, 19.3)),
    (233.42, 4.87, None),
    (26.449, 5.54, (1.497, 81.5)),  # 15
    (-61.434, 3.13, None),
    (33.156, 3.83, (1.95906, 17.5)),
    (352.565, 4.89, None),
    (-62.492, 1.1, (1.86966, 20)),
    (74.819, 2.81, None),  # 20
    (-64.366, 1.6, (1.88202, 37.2)),
    (-348.609, 3.47, None),
    (57.982, 3.37, (1.883, 40.8)),
    (209.001, 12.02, None),
    (0.0, 1.0, (1.51633, 64.1)),  # 25
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.39713e-06, -6.1893e-08, 1.64082e-10, -2.13584e-13),
    4: (0.0, -1.35737e-05, -1.22108e-07, 2.45038e-10, -4.58318e-13),
    21: (0.0, -1.81608e-05, -1.52507e-07, -1.75893e-10, 0.0),
    22: (0.0, 3.57569e-05, -6.07934e-08, 0.0, 0.0),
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

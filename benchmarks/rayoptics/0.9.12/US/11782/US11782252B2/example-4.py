"""US11782252B2/example-4: wide-angle lens, 15 elements, 20.485 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 20.485 / 1.44
HALF_FIELD = 46.565

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.082, 3.67, (1.963, 24.1)),  # 1
    (114.339, 0.25, None),
    (78.465, 2.2, (1.91082, 35.3)),
    (20.152, 11.46, None),
    (-667.984, 2.0, (1.4971, 81.6)),  # 5
    (22.069, 4.48, None),
    (41.136, 5.68, (1.963, 24.1)),
    (-369.876, 9.33, None),
    (-27.196, 1.15, (1.90366, 31.3)),
    (-96.314, 1.6, None),  # 10
    (89.37, 5.12, (2.00069, 25.5)),
    (-60.812, 6.29, None),
    (0.0, 0.81, None),  # 13: stop
    (66.463, 8.86, (1.497, 81.5)),
    (-25.422, 1.1, (1.86966, 20)),  # 15
    (86.939, 0.3, None),
    (32.356, 1.3, (2.00272, 19.3)),
    (20.596, 9.45, (1.76802, 49.2)),
    (-195.625, 5.46, None),
    (41.001, 6.36, (1.98612, 16.5)),  # 20
    (-249.338, 2.92, None),
    (57.264, 5.49, (1.497, 81.5)),
    (-84.644, 0.2, None),
    (-115.46, 1.3, (1.74, 28.3)),
    (38.29, 7.14, None),  # 25
    (-57.42, 1.5, (1.9515, 29.8)),
    (160.409, 0.3, None),
    (71.732, 5.79, (1.816, 46.6)),
    (-80.375, 11.3, None),
    (0.0, 1.0, (1.51633, 64.1)),  # 30
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.32632e-07, -9.91938e-09, 4.49119e-11, -7.81269e-14),
    6: (0.0, -2.47848e-05, -3.94834e-08, 7.90588e-11, -2.92105e-13),
    19: (0.0, 7.76814e-06, -1.07177e-09, -2.42865e-12, -4.3454e-15),
    26: (0.0, -3.12808e-05, -3.54254e-08, -2.51064e-10, 0.0),
    27: (0.0, 2.47568e-06, 0.0, 0.0, 0.0),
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

"""US11092780B2/data-1: camera lens, 15 elements, 83 mm, f/1.24. RayOptics 0.9.12.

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
    (98.275, 4.07, (1.80809, 22.8)),  # 1
    (151.142, 0.4, None),
    (63.222, 14.28, (1.497, 81.5)),
    (-341.659, 2.8, (1.65412, 39.7)),
    (58.534, 16.39, None),  # 5
    (46.793, 9.64, (1.76385, 48.5)),
    (185.232, 0.4, None),
    (45.601, 7.74, (1.59522, 67.7)),
    (124.419, 4.63, None),
    (91.507, 2.0, (1.85478, 24.8)),  # 10
    (29.71, 10.32, None),
    (0.0, 5.9, None),  # 12: stop
    (-55.801, 1.49, (1.66565, 35.6)),
    (57.838, 1.0, (1.60401, 29.8)),
    (83.214, 9.22, (1.883, 40.8)),  # 15
    (-38.6, 0.58, None),
    (-34.788, 1.58, (1.59551, 39.2)),
    (53.255, 5.82, (1.90043, 37.4)),
    (-174.377, 1.5, None),
    (152.302, 7.9, (1.91082, 35.3)),  # 20
    (-45.905, 1.67, (1.69895, 30.1)),
    (287.993, 5.78, None),
    (-57.669, 1.8, (1.57501, 41.5)),
    (746.66, 1.03, None),
    (157.66, 3.17, (1.91082, 35.3)),  # 25
    (-615.816, 11.68, None),
    (0.0, 2.3, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.77855e-06, 7.81665e-11, 3.38477e-13),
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

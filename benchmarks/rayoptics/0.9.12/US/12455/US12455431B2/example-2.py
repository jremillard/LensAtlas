"""US12455431B2/example-2: wide-angle lens, 9 elements, 7.721 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 7.721 / 2.88
HALF_FIELD = 45.746

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.072, 0.4, (1.59522, 67.7)),  # 1
    (3.851, 2.66, None),
    (-8.092, 0.4, (1.51823, 58.9)),
    (6.019, 1.9, (1.816, 46.6)),
    (-12.534, 1.19, None),  # 5
    (0.0, 1.0, None),  # 6: stop
    (4.224, 2.11, (1.437, 95.1)),
    (58.578, 0.1, None),
    (6.033, 1.47, (1.497, 81.6)),
    (-29.754, 0.4, (1.75211, 25)),  # 10
    (8.536, 0.82, None),
    (23.704, 0.5, (1.85135, 40.1)),
    (200.01, 1.4, None),
    (-17.843, 0.4, (1.816, 46.6)),
    (77.842, 2.65, None),  # 15
    (24.815, 2.89, (1.85135, 40.1)),
    (-62.373, 0.5, None),
    (0.0, 0.59, (1.51633, 64.1)),
    (0.0, 0.71, None),
    (0.0, 0.5, (1.51633, 64.1)),  # 20
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -2.25054e-03, -7.6082e-04, -1.64662e-05, 0.0),
    13: (0.0, 1.38431e-03, -6.2538e-04, -1.06729e-05, 4.98781e-06),
    16: (0.0, 2.93176e-04, -4.11486e-06, 8.3965e-08, -6.67871e-10),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

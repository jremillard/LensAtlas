"""US12782696B2/example-5: camera lens, 7 elements, 15.4 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 15.4 / 1.6
HALF_FIELD = 17.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.1852, 1.602, (1.8108, 46.5)),  # 1
    (65.0858, 0.2, None),
    (11.3761, 1.56, (1.89126, 40.8)),
    (13.9166, 1.42, None),
    (-17.5996, 0.6, (1.73902, 32.23)),  # 5
    (10.4013, 1.474, None),
    (0.0, 1.566, None),  # 7: stop
    (15.1455, 3.464, (1.89126, 40.8)),
    (-26.1438, 0.885, None),
    (17.0821, 4.45, (1.62172, 63.39)),  # 10
    (-7.4849, 2.5, (1.86746, 25.15)),
    (-14.3048, 3.833, None),
    (-7.0976, 0.797, (1.69804, 31.14)),
    (-25.4844, 0.5, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 15
    (0.0, 2.572, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.077, None),
]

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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""US12736792B2/embodiment-1: microscope objective, 9 elements, 20.014 mm, f/1.588. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 20.014 / 1.588
HALF_FIELD = 4.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -5.79, None),  # 1: stop
    (-15.055, 1.05, (1.618, 63.41)),
    (24.448, 0.0, None),
    (24.448, 3.4, (2.0007, 25.43)),
    (98.159, 3.46, None),  # 5
    (-34.593, 14.03, (1.883, 40.85)),
    (-27.716, 0.56, None),
    (0.0, 12.28, (1.8501, 30.06)),
    (45.637, 0.0, None),
    (45.637, 5.51, (1.5928, 68.34)),  # 10
    (-38.554, 0.1, None),
    (25.737, 6.4, (1.4378, 94.52)),
    (-57.37, 0.0, None),
    (-57.37, 1.05, (1.8467, 23.79)),
    (27.554, 0.0, None),  # 15
    (27.554, 5.21, (1.4565, 90.47)),
    (-93.069, 0.1, None),
    (25.565, 10.87, (1.946, 17.94)),
    (55.337, 25.349, None),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

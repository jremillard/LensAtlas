"""US10746974B2/embodiment-6: telephoto lens, 17 elements, 784 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 784 / 5.8
HALF_FIELD = 1.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (223.003, 14.48, (1.53775, 74.7)),  # 1
    (-3450.162, 138.02, None),
    (113.049, 13.26, (1.437, 95.1)),
    (-327.029, 0.22, None),
    (-301.122, 1.5, (1.834, 37.34)),  # 5
    (130.462, 0.64, None),
    (88.571, 10.07, (1.437, 95.1)),
    (498.274, 42.23, None),
    (84.302, 3.64, (1.89286, 20.36)),
    (128.304, 0.5, None),  # 10
    (94.662, 2.0, (1.7725, 49.6)),
    (43.939, 8.71, (1.43387, 95.1)),
    (131.943, 12.59, None),
    (0.0, 9.83, None),  # 14: stop
    (1362.772, 1.5, (1.60311, 60.64)),  # 15
    (85.457, 42.15, None),
    (132.671, 1.2, (1.89286, 20.36)),
    (34.498, 6.06, (1.6398, 34.46)),
    (-136.656, 1.0, None),
    (76.687, 4.33, (1.76182, 26.52)),  # 20
    (-71.885, 1.2, (1.72916, 54.68)),
    (40.105, 4.02, None),
    (-77.013, 1.2, (1.76385, 48.51)),
    (273.973, 6.94, None),
    (52.952, 3.83, (1.6727, 32.1)),  # 25
    (-282.362, 55.89, None),
    (-45.375, 1.2, (1.43875, 94.66)),
    (46.056, 8.45, (1.59551, 39.24)),
    (-30.267, 1.3, (1.92286, 20.88)),
    (-67.314, 5.68, None),  # 30
    (0.0, 2.2, (1.51633, 64.14)),
    (0.0, 77.45, None),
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

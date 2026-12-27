"""LensLibrary/schlieren_system: two concave mirrors used off axis. RayOptics 0.9.12.

The rays are aimed at points of the stop mirror, which fill its semi-diameter of 152.
"""

import json
import math

import numpy as np
from rayoptics.elem.surface import DecenterData
from rayoptics.environment import OpticalModel, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (450.0, 550.0, 650.0)
STOP_RADIUS = 152.0

# Surface: (radius, thickness, "REFL" for a mirror), or a coordinate break
# ("CB", thickness, decenter x, decenter y, tilt x, tilt y, tilt z). Radius 0 is flat.
ROWS = [
    ("CB", 0.0, 0, 0, -4.5, 0, 0),
    (-3048.0, -1524.0, "REFL"),  # stop
    ("CB", 0.0, 0, -119.9414012, 0, 0, 0),
    (0.0, -1524.0),
    ("CB", 0.0, 0, -119.9414012, 0, 0, 0),
    (3048.0, 1524.0, "REFL"),
    ("CB", 0.0, 0, -119.9414012, 4.5, 0, 0),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = 1524.0
for i, row in enumerate(ROWS, start=1):
    if row[0] == "CB":
        _, thickness, x, y, tx, ty, tz = row
        sm.add_surface([0.0, thickness])
        # The package's alpha and beta are left-handed.
        sm.ifcs[i].interact_mode = "phantom"
        sm.ifcs[i].decenter = DecenterData("decenter", x=x, y=y, alpha=-tx, beta=-ty, gamma=tz)
        sm.ifcs[i].decenter.update()
    else:
        sm.add_surface([row[0], row[1], *row[2:]])
for i, row in enumerate(ROWS, start=1):
    sm.gaps[i].thi = row[1]
sm.stop_surface = 2
sm.update_model()  # the element model cannot represent these interfaces

mirror = sm.ifcs[2].profile
rotation, origin = sm.lcl_tfrms[0]  # from the object to the first surface


def distance(x, y, wavelength):
    """Ray from the object point on the axis to (x, y) of the stop mirror."""
    point = np.array([x, y, mirror.sag(x, y)])  # surfaces 1 and 2 share their frame
    direction = rotation.T @ point + origin
    direction /= np.linalg.norm(direction)
    try:
        ray, _, _ = trace.trace(sm, np.zeros(3), direction, wavelength)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    distance(r * math.cos(t), r * math.sin(t), w)
    for w in WAVELENGTHS
    for r in np.linspace(0, STOP_RADIUS, 41)
    for t in np.linspace(0, 2 * math.pi, 145)
)
print(json.dumps({"zemax_ih": float(largest)}))

"""LensLibrary/WIYN: 3.5 m WIYN telescope. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import Conic
from rayoptics.elem.surface import Circular
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (550.0,)
EPD = 7000.0
ANGLES = (0.0, 0.14, 0.2)
STOP = 2
HOLES = {1: 650.0}  # surface: radius of its hole
START = 10000.0  # distance from the start of the rays to the first surface

ROWS = [  # radius (0 is flat), thickness, "REFL" for a mirror, conic constant
    (0.0, 4300.0),
    (-12253.5, -4202.869, "REFL", -1.0708),  # stop
    (-5332.0, 4202.869, "REFL", -3.74),
    (0.0, 2708.511447),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(ANGLES), flds=list(ANGLES))
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, *mirror) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *mirror[:1]])
    if len(mirror) > 1:
        sm.ifcs[i].profile = Conic(r=radius, cc=mirror[1])
    if i == STOP:
        sm.set_stop()
opm.update_model()
data = opm["analysis_results"]["parax_data"].fod
for i, ifc in enumerate(sm.ifcs):
    ifc.max_aperture = 1e10
    if i in HOLES:
        ifc.clear_apertures = [Circular(radius=HOLES[i], is_obscuration=True)]
sm.gaps[0].thi = START  # the rays start on a plane this far in front
opm.update_model()


def trace_ray(angle, x, y, wavelength, check=True):
    """``x``, ``y`` are on the paraxial entrance pupil."""
    a = math.radians(angle)
    direction = np.array([0.0, math.sin(a), math.cos(a)])
    start = np.array([x, y - math.tan(a) * (data.enp_dist + START), 0.0])
    return trace.trace(sm, start, direction, wavelength, check_apertures=check)[0]


def distance(angle, px, py, wavelength):
    try:
        ray = trace_ray(angle, px * EPD / 2, py * EPD / 2, wavelength)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    distance(angle, r * math.cos(t), r * math.sin(t), w)
    for angle in ANGLES
    for w in WAVELENGTHS
    for r in np.linspace(0, 1, 41)
    for t in np.linspace(0, 2 * math.pi, 73)
)
focal = abs(data.efl)
# Chief ray through the vertex of the stop (inside the hole, so without apertures).
chief = trace_ray(0.2, 0.0, 0.0, WAVELENGTHS[0], check=False)
height = math.hypot(chief[-1][0][0], chief[-1][0][1])
print(json.dumps({
    "f": float(focal),
    "fno": float(focal / EPD),
    "scale": float(math.degrees(1 / focal) * 3600),
    # The last surface with power is the secondary; the plane after it is a dummy.
    "bf": float(ROWS[-2][1] + data.bfl),
    "dist": float(100 * (height / (focal * math.tan(math.radians(0.2))) - 1)),
    "zemax_f": float(focal),
    "zemax_ih": float(largest),
}))

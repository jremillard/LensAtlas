"""LensLibrary/Keck_f13: 10 m Keck telescope, f/13.7 secondary. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import Conic
from rayoptics.elem.surface import Circular
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (1000.0,)
EPD = 10949.0
ANGLES = (0.0, 0.02)
STOP = 2
HOLES = {2: 1000.0}  # surface: radius of its hole
START = 20000.0  # distance from the start of the rays to the first surface

ROWS = [  # radius (0 is flat), thickness, "REFL" for a mirror, conic constant
    (0.0, 17500.0),
    (-34974.00005, -15394.985, "REFL", -1.003683),  # stop
    (-4737.915994, 15394.985, "REFL", -1.644326),
    (0.0, 2500.019428),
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
# The last surface with power is the secondary; the plane after it is a dummy.
to_focus = ROWS[-2][1] + data.bfl
print(json.dumps({
    "f": float(abs(data.efl)),
    "bf": float(to_focus),
    "zemax_f": float(abs(data.efl)),
    "zemax_ih": float(largest),
}))

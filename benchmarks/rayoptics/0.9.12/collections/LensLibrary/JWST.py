"""LensLibrary/JWST: three-mirror telescope, f = 116 m. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import Conic
from rayoptics.elem.surface import Circular
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (600.0, 1000.0, 10000.0, 28500.0)
EPD = 7000.0
ANGLES = (0.0, 0.04, 0.0566667)
STOP = 2
HOLES = {1: 407.0}  # surface: radius of its hole
START = 10000.0  # distance from the start of the rays to the first surface

ROWS = [  # radius (0 is flat), thickness, "REFL" for a mirror, conic constant
    (0.0, 7500.0),
    (-16000.0, -7187.9, "REFL", -0.995737),  # stop
    (-1895.7, 5672.4, "REFL", -1.716789),
    (0.0, 2455.3),  # first image
    (-3320.9, -5120.191518, "REFL", -0.624719),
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
print(json.dumps({
    "zemax_f": float(abs(data.efl)),
    "zemax_bf": float(data.bfl),
    "zemax_ih": float(largest),
}))

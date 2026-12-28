"""US1792917A/library-1: symmetrical photographic lens by Merte, f/4.5. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
F_NUMBER = 4.5
STOP = 6
START = 10.0  # object plane in front of the first vertex for the traced rays
FIELDS = {  # angle: VDY, VCY; the pupil is centered in x, so VCX plays no part
    0.0: (0.0, 0.0),
    21.0: (0.0212309, 0.262125),
    32.5: (-0.00934266, 0.561997),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number), Zemax indices at WAVELENGTHS
    (25.9, 5.12, (1.61087, 55.8), (1.6184968, 1.6108722, 1.6075537)),
    (-96.1, 2.31, (1.53994, 47.4), (1.5479841, 1.5400022, 1.5365963)),
    (18.41, 0.75, (), ()),
    (23.78, 3.48, (1.56064, 61.1), (1.5673726, 1.5610018, 1.5581945)),
    (35.54, 2.9, (), ()),
    (0.0, 2.8, (), ()),  # stop
    (-33.12, 3.96, (1.56064, 61.1), (1.5663612, 1.5600018, 1.5571995)),
    (-22.74, 1.57, (), ()),
    (-18.14, 1.88, (1.53994, 47.4), (1.5479841, 1.5400022, 1.5365963)),
    (77.38, 5.56, (1.61087, 55.8), (1.6184968, 1.6108722, 1.6075537)),
    (-25.37, 86.82209917, (), ()),
]


def build(zemax, object_distance=1e10, epd=1.0):
    """The lens of the patent, or with the rounded glasses of the Zemax file."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=32.5, flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass, listed) in enumerate(ROWS, start=1):
        if glass and zemax:
            glass = (InterpolatedMedium(f"n{number}", pairs=list(zip(WAVELENGTHS, listed))),)
        sm.add_surface([radius, thickness, *glass])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


zemax = first_order(build(zemax=True))
epd = zemax.efl / F_NUMBER
# The rays fill the paraxial size of the stop.
stop_radius = abs(build(True, epd=epd)["analysis_results"]["parax_data"].ax_ray[STOP][0])
lens = build(True, START, epd)["seq_model"]


def aim(target, guess, direction, wavelength):
    """Newton iteration for the start height of the ray through height `target` on the stop."""

    def shoot(y):
        return trace.trace(lens, np.array([0.0, y, 0.0]), direction, wavelength)[0]

    y = guess
    for _ in range(40):
        ray = shoot(y)
        miss = ray[STOP][0][1] - target
        if abs(miss) < 1e-9:
            return ray, y
        y -= miss * 1e-6 / (shoot(y + 1e-6)[STOP][0][1] - target - miss)
    raise RuntimeError("ray not aimed")


largest = 0.0
for degrees, (vdy, vcy) in FIELDS.items():
    angle = math.radians(degrees)
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    for wavelength in WAVELENGTHS:
        for py in (vdy + 1 - vcy, vdy - 1 + vcy):  # top and bottom edge rays
            y = -math.tan(angle) * (zemax.enp_dist + START)
            for part in np.linspace(0.0, 1.0, 11):  # from the center of the stop outwards
                ray, y = aim(part * py * stop_radius, y, direction, wavelength)
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

out = {
    "f": first_order(build(zemax=False)).efl,
    "zemax_f": abs(zemax.efl),
    "zemax_bf": zemax.bfl,
    "zemax_ih": largest,
}
print(json.dumps(out))

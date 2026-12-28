"""LensLibrary/Smith1998b: Tessar camera lens, f/3.5. RayOptics 0.9.12.

RayOptics gets the indices of the Zemax report, so there is one model for each wavelength.
"""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVES = (486.1327, 587.5618, 656.2725)
MAIN = 1  # the d line
FNO = 3.5
ANGLES = (0.0, 11.3, 22.6)
STOP = 6
START = 10.0  # the rays start on a plane this far in front of surface 1

# refractive index at each of the wavelengths
LAFN21 = (1.7999198, 1.7883089, 1.7833135)
SF15 = (1.7154602, 1.6989513, 1.6922146)
F5 = (1.6146123, 1.6034203, 1.5987453)

ROWS = [  # radius (0 is flat), thickness, glass
    (0.0, 4.0, None),
    (22.5851, 3.5, LAFN21),
    (3174.661, 4.005808, None),
    (-39.77737, 1.5, SF15),
    (20.74764, 2.0, None),
    (0.0, 4.06086, None),  # stop
    (-502.9552, 1.5, F5),
    (47.47455, 3.5, LAFN21),
    (-28.85977, 42.58433, None),
]


def build(wave=MAIN, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["image", "f/#"], value=FNO)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=ANGLES[-1], flds=list(ANGLES))
    osp["wvls"] = WvlSpec([(WAVES[wave], 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        medium = [ConstantIndex(glass[wave], f"n{glass[wave]}")] if glass else []
        sm.add_surface([radius, thickness, *medium])
        if i == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


first_order = build()["analysis_results"]["parax_data"].fod


def largest():
    """Largest distance from the image center of the top and bottom edge rays of the pupil."""
    # The rays fill the paraxial entrance pupil of the main wavelength.
    pupil, radius = first_order.enp_dist, first_order.enp_radius
    out = 0.0
    for wave, nm in enumerate(WAVES):
        sm = build(wave, START)["seq_model"]
        for angle in map(math.radians, ANGLES):
            direction = np.array([0.0, math.sin(angle), math.cos(angle)])
            for edge in (radius, -radius):
                start = np.array([0.0, edge - (START + pupil) * math.tan(angle), 0.0])
                ray, _, _ = trace.trace(sm, start, direction, nm)
                out = max(out, math.hypot(*ray[-1][0][:2]))
    return out


out = {"zemax_f": abs(float(first_order.efl))}
out["zemax_bf"] = float(first_order.bfl)
out["zemax_ih"] = largest()
print(json.dumps(out))

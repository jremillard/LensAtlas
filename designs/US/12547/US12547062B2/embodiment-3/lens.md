# Projection lens with intermediate picture, two plastic blocks and concave mirror, 117 times

- lens: US12547062B2/embodiment-3
- source: US12547062B2
- example: Embodiment 3, tables 9 to 12 in text.md
- type: projection lens with mirror
- elements: 14
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for very short distances, traced from the liquid crystal display to the screen. A
lens group makes a small real picture inside a block of plastic. The block turns the light by 90
degrees; a concave mirror behind it throws the picture onto the screen. The mirror is the rear face
of a second block; the light leaves that block through its lower face. By Seiko Epson Corporation,
from the patent "Optical system and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and angles of the patent, which are measured from the concave
  mirror.

## System

- Object at a distance of 22 from surface 1.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/3.3 for drawings.
- Field: object heights up to 15.18.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 37.3 | 1.5168 / 64.17 | prism that joins the colors |
| 2 | sphere | infinity | 0.409841 | air |  |
| 3 | sphere | -590.67796 | 10 | 1.601496 / 58.49 |  |
| 4 | sphere | -42.72242 | 3 | air |  |
| 5 | even asphere | -31.66863 | 2 | 2.0011 / 28.26 | asphere |
| 6 | even asphere | -61.151 | 0.5 | air | asphere |
| 7 | sphere | 144.2152 | 2 | 2.001 / 29.13 |  |
| 8 | sphere | 122.54476 | 0.5 | air |  |
| 9 | sphere | 90.65158 | 7.654132 | 1.50504 / 72.69 |  |
| 10 | sphere | 654.66116 | 0.5 | air |  |
| 11 | sphere | 112.00335 | 2 | 1.879323 / 36.94 |  |
| 12 | sphere | 76.00335 | 1.535871 | air |  |
| 13 | sphere | 92.61405 | 20 | 1.480772 / 78.39 |  |
| 14 | sphere | -46.55932 | 80 | air |  |
| 15 | sphere | infinity | 78.806011 | air | stop |
| 16 | even asphere | 68.368 | 7.570544 | 1.509398 / 56.47 | asphere |
| 17 | even asphere | 94.93422 | 71.132325 | air | asphere |
| 18 | sphere | -1518.99365 | 19.999983 | 2.0025 / 19.32 |  |
| 19 | sphere | -155.81886 | 17.456943 | air |  |
| 20 | sphere | 71.47955 | 30 | 1.529865 / 45.9 |  |
| 21 | sphere | -121.50056 | 1.883188 | air |  |
| 22 | sphere | -101.70642 | 2 | 2.0027 / 19.32 |  |
| 23 | sphere | 82.52373 | 31.678777 | air |  |
| 24 | sphere | -105.69324 | 4.989296 | 1.437001 / 95.1 |  |
| 25 | sphere | -89.28078 | 17.118289 | air |  |
| 26 | even asphere | -23.55002 | 8 | 1.509398 / 56.47 | asphere |
| 27 | even asphere | -165.55002 | 43.658778 | air | asphere |
| 28 | even asphere | -100 | 87 | 1.509398 / 56.47 | plastic block, front face, asphere |
| 29 | even asphere | -2014.46301 | 3.472339 | air | plastic block, rear face, asphere |
| 30 | even asphere | 138.80012 | 64 | 1.509398 / 56.47 | second plastic block, asphere |
| 31 | even asphere | -33.36242 | -44.679 | mirror | concave mirror, asphere |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | -80 | -80 | air | second plastic block, exit face |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 3.694405E-06 | -8.028217E-09 | 6.506012E-12 | -1.527956E-15 |
| 6 | -1 | 7.654845E-06 | -6.949011E-09 | 8.188262E-12 | -2.860017E-15 |
| 16 | -1 | 2.143317E-06 | 1.366512E-09 | -1.450751E-13 | 1.382604E-16 |
| 17 | -1 | 2.748365E-06 | 1.549676E-09 | 1.723083E-13 | 1.058483E-16 |
| 26 | -1.133807 | 4.559836E-06 | -3.539447E-09 | 1.671317E-12 | -2.300276E-16 |
| 27 | -59.58633 | -4.700304E-06 | 1.031617E-09 | -2.69451E-13 | 5.580673E-17 |
| 28 | -10.74643 | 2.368596E-06 | -7.978636E-10 | 1.397035E-13 | -9.252121E-18 |
| 29 | -1.115037e+43 | 2.160545E-06 | -1.808458E-09 | 3.726332E-13 | -2.502569E-17 |
| 30 | -48.6632 | 2.274983E-06 | -7.397958E-10 | -8.793892E-15 | 1.526278E-18 |
| 31 | -1.098222 | 1.57618E-06 | -1.305372E-10 | -2.869818E-14 | 3.836358E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 32 | 0 | -80 | 90 | 0 | 0 | decenter first |
| 34 | 0 | -156.321 | -90 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the picture on the screen | ray through the middle of the stop from the object height -15.18 | 1773.613 | mm | 3 | printed | Embodiment 3, table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the F-number above is the one at the display, numerical aperture 0.15.
- Field: object heights from -1.38 to -15.18 mm, on one side of the axis.
- A flat mirror at 45 degrees inside the plastic block folds the axis. The table here is
  straightened: the flat mirror is left out, the glass before and behind it is one thickness, and
  all signs behind the fold are turned.
- Misprint corrected: the radius of surface 16 is printed 94.28008 and taken as 68.368. As printed
  all beams are blurred by 150 mm or more on the screen. With each number of the table freed in
  turn, this one alone makes all fields sharp at once, by a factor of several hundred; the value
  68.368 is calculated.
- The indices of the prism (-1.516800) and of surface 20 (-1.529865) are printed with a minus sign,
  which is a misprint.
- Beams with a numerical aperture of 0.15 meet on the screen within 0.33, 0.45, 0.40, 0.57, 0.98
  (rms). Their middle rays land -161, -564, -966, -1369, -1773 from the axis for the object heights
  -1.38, -4.83, -8.28, -11.73, -15.18.
- The table prints 1773.613 as the half size of the picture, which is that of the outermost printed
  ray (calculated 1772.8). It is a second proof of the corrected radius.
- The table was read by an AI from the text of the patent and traced before it was taken.

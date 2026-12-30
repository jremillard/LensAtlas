# Spectrograph with a grating, 675 to 855 nm, f/1.2

- lens: US5644396A/table-1
- source: US5644396A
- example: Table 1, in text.md
- type: spectrometer
- elements: 3
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.765
- reading: AI

## Description

A small, bright spectrograph for red and near infrared light, by Hewlett-Packard, made for Raman
measurements. One lens makes the light from a fiber parallel, a flat grating splits it by color and
one more lens images the spectrum onto a detector. It needs only two lenses because each has one
aspheric face.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x. A positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- Grating: the lines are parallel to x and equally spaced along y.
  sin(out) - sin(in) = order x wavelength x line density, both angles in the YZ plane.

## System

- Object at a distance of 24.04169 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.38.
- Fields, object height in mm, in y: 0, 0.304.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|---|
| 1 | sphere | -63.323 | 8.5 | F2 | 12.5 | S2 in the patent |
| 2 | conic | -14.80086 | 42.07296 | air | 12.5 | S3 |
| 3 | sphere | infinity | 0 | air | 11 | stop, S4 |
| 4 | coordinate break |  | 0 |  |  | S5, turns to the grating |
| 5 | grating | infinity | 0 | mirror | 15 | S6, 1200 lines/mm, order 1 |
| 6 | coordinate break |  | 0 |  |  | S7, turns back |
| 7 | coordinate break |  | -42.07296 |  |  | S8 and S9, turns to the axis of the second lens |
| 8 | even asphere | -21.79855 | -11 | F2 | 15 | S10 |
| 9 | sphere | 45.316 | -8.32212 | air | 15 | S11 |
| 10 | sphere | infinity | -0.92468 | BK7 | 12.5 | S12, window |
| 11 | sphere | infinity | -10.52461 | air | 12.5 | S13 |
| 12 | coordinate break |  | 0 |  |  | tilt of the detector |
| 13 | sphere | infinity |  |  |  | S14, detector, image |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -9.63621 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 9.63621 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 40 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -1.4707 | 0 | 0 | decenter first |

Glasses are from Schott, as in the patent: F2 has the index 1.62004 and the Abbe number 36.37, BK7 1.5168 and 64.17.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.45395 | 0 | 0 | 0 | 0 |
| 8 | 0 | 1.9396e-05 | 6.8114e-09 | 7.8515e-11 | -1.485e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dispersion | distance on the detector between the images of the two end colors, mean over all rays | 0.675 and 0.855 um, object height 0, NA 0.34 | 8.8 | mm | 0.06 | printed | text of the preferred embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has lost the minus signs of the exponents ("1.9396E 05"). They are E-05, E-09, E-11 and E-14: with them each color comes together to a spot of 12 to 19 micrometers (rms) on the detector.
- Calculated with these numbers: the images of 675 and 855 nm are 8.83 mm apart. The patent says 8.8 mm.
- The light source is 0.608 mm in diameter. The patent calls the light collection f/1.2, so the numerical aperture is 0.38.
- The tilts are those of the program OSLO, with the same sign as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
